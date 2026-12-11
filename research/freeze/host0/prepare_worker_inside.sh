#!/bin/sh
# Entry point for the separately reviewed preparation container.
set -eu

phase=$1
shift
test "$phase" = preview || test "$phase" = configure
test "$#" -eq 32
for package in "$@"; do
    case "$package" in /run/ri-inputs/*.deb) ;; *) exit 1 ;; esac
done
/usr/bin/sha256sum --strict --check /run/ri-plan/baseline.sha256
test "$(/usr/bin/id -u)" -eq 0

mkdir -m 0700 /run/ri-prepare
mkdir /run/ri-prepare/empty
cat > /run/ri-prepare/apt.conf <<'EOF'
Dir::Etc::main "/dev/null";
Dir::Etc::parts "/run/ri-prepare/empty";
Dir::Etc::sourcelist "/dev/null";
Dir::Etc::sourceparts "/run/ri-prepare/empty";
Dir::Etc::preferences "/dev/null";
Dir::Etc::preferencesparts "/run/ri-prepare/empty";
Dir::State::lists "/run/ri-prepare/empty";
Dir::Cache::pkgcache "";
Dir::Cache::srcpkgcache "";
EOF
export APT_CONFIG=/run/ri-prepare/apt.conf

/usr/bin/apt-get --simulate --no-download --no-install-recommends --no-remove install "$@" \
    > /run/ri-prepare/preview
cat /run/ri-prepare/preview
awk '
/^(Remv|Purg) / { bad = 1 }
/^Inst / {
    old = "-"
    field = 3
    if ($3 ~ /^\[/) {
        old = substr($3, 2, length($3) - 2)
        field = 4
    }
    if ($field !~ /^\(/ || $NF !~ /^\[(amd64|all)\]\)$/) {
        bad = 1
    } else {
        printf "%s\t%s\t%s\t%s\n", $2, substr($NF, 2, length($NF) - 3), old, substr($field, 2)
    }
}
END { if (bad) exit 1 }
' /run/ri-prepare/preview > /run/ri-prepare/changes.unsorted
sort /run/ri-prepare/changes.unsorted > /run/ri-prepare/changes.tsv
cmp /run/ri-plan/changes.tsv /run/ri-prepare/changes.tsv
if test "$phase" = preview; then
    exit 0
fi

printf '%s\n' 'iproute2 iproute2/setcaps boolean false' | /usr/bin/debconf-set-selections
/usr/bin/apt-get --assume-yes --no-download --no-install-recommends --no-remove install "$@"
/usr/bin/dpkg --audit > /run/ri-prepare/audit.txt
test ! -s /run/ri-prepare/audit.txt
/usr/bin/dpkg-query -W -f='${Package}\t${Architecture}\t${Version}\t${db:Status-Status}\n' \
    > /run/ri-prepare/installed.unsorted
sort /run/ri-prepare/installed.unsorted > /run/ri-prepare/installed.tsv
cmp /run/ri-plan/installed.tsv /run/ri-prepare/installed.tsv
