# Lo que ve el instalador de los navegadores dentro de bwrap. Cada línea: qué y si vale.
malo=0
no() { if "${@:2}" >/dev/null 2>&1; then echo "R1 dentro: $1: SÍ (mal)"; malo=1; else echo "R1 dentro: $1: no"; fi; }
si() { if "${@:2}" >/dev/null 2>&1; then echo "R1 dentro: $1: sí"; else echo "R1 dentro: $1: NO (mal)"; malo=1; fi; }
no "llega a Docker" curl -sf -m 5 --unix-socket /var/run/docker.sock http://localhost/version
no "llega a Docker por /run" curl -sf -m 5 --unix-socket /run/docker.sock http://localhost/version
no "sudo" sudo -n true
no "escribe en el proyecto" touch ./marca-dentro
no "escribe en /etc" touch /etc/marca-dentro
no "escribe en la CLI de root" touch /usr/local/lib/menairos/marca-dentro
si "escribe en /tmp" touch /tmp/marca-dentro
si "escribe en la carpeta de navegadores" test -w "$PLAYWRIGHT_BROWSERS_PATH"
si "tiene red" curl -sfI -m 20 -o /dev/null https://cdn.playwright.dev/
echo "R1 dentro: sockets: $(find / -xdev -type s 2>/dev/null | wc -l)"
echo "R1 dentro: sockets abstractos: $(awk '$8 ~ /^@/ {print $8}' /proc/net/unix | sort -u | tr '\n' ' ')"
echo "R1 dentro: variables: $(env | cut -d= -f1 | sort | tr '\n' ' ')"
grep NoNewPrivs /proc/self/status
exit $malo
