"""Read-only tests against one inert child in the current sandbox."""

import os
import select
import subprocess
import sys
import unittest

from host_process_observer import open_task_proc, read_host_descriptors, read_host_observation


class HostProcessObserverTests(unittest.TestCase):
    def start_child(self):
        child = subprocess.Popen(
            [sys.executable, "-I", "-B", "-c",
             "import sys; print('ready', flush=True); sys.stdin.buffer.read(1)"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        )

        def cleanup():
            child.stdin.close()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=5)
            child.stdout.close()

        self.addCleanup(cleanup)
        self.assertTrue(select.select([child.stdout], [], [], 5)[0])
        self.assertEqual(child.stdout.readline(), b"ready\n")
        return child

    def test_collects_two_matching_samples_from_live_task(self):
        child = self.start_child()
        with open_task_proc(child.pid) as (pidfd, proc_dir):
            first = read_host_observation(child.pid, pidfd, proc_dir)
            second = read_host_observation(child.pid, pidfd, proc_dir)
        self.assertEqual(first, second)
        self.assertEqual(first.pid, child.pid)
        self.assertTrue(first.pidfd_alive)
        self.assertTrue(first.cgroup_path.startswith("/"))
        self.assertEqual(first.namespaces["pid"], os.readlink("/proc/self/ns/pid"))

    def test_reads_descriptor_targets_of_the_pinned_child(self):
        child = self.start_child()
        with open_task_proc(child.pid) as (pidfd, proc_dir):
            descriptors = read_host_descriptors(child.pid, pidfd, proc_dir)
        self.assertTrue(descriptors["0"].startswith("pipe:["))

    def test_rejects_wrong_pid_and_defunct_pidfd(self):
        child = self.start_child()
        with open_task_proc(child.pid) as (pidfd, proc_dir):
            with self.assertRaisesRegex(ValueError, "pidfd and task PID differ"):
                read_host_observation(os.getpid(), pidfd, proc_dir)
            child.stdin.close()
            child.wait(timeout=5)
            with self.assertRaisesRegex(ValueError, "pidfd is no longer live"):
                read_host_observation(child.pid, pidfd, proc_dir)
