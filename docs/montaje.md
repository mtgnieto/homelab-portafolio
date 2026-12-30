# Del primer arranque al acceso remoto

[Portada](../README.md) · [Operación](operacion.md)

Esta es la secuencia seguida en el equipo. Las instrucciones de particionado y los identificadores específicos de la tarjeta se han omitido para evitar sobrescribir un disco al reutilizar la guía.

## 1. Arrancar sin lector de tarjetas

El ordenador disponible no tenía lector de microSD. Con Raspberry Pi Imager preparé un pendrive de 8 GB para una Raspberry Pi 3 B+. Definí el usuario de administración y el Wi-Fi, habilité SSH y dejé Raspberry Pi Connect desactivado. El sistema instalado se identifica como Debian 13 Trixie, arquitectura `aarch64`.

Durante el primer arranque el nombre local tardó en resolver. Más tarde ya respondía al ping y el puerto 22 todavía rechazaba conexiones. Esperé al inicio del servicio SSH antes de investigar credenciales. Son tres pruebas distintas: resolución del nombre, alcance de la IP y disponibilidad de SSH.

## 2. Recuperar espacio y medir la memoria

El sistema solo disponía de unos 1,5 GiB libres después de instalar Docker. El archivo `/var/swap` estaba asociado a un dispositivo de bucle usado como respaldo de ZRAM. Tras ajustar el sistema quedó activa ZRAM de unos 904 MiB y `backing_dev` devolvió `none`. La raíz pasó a tener unos 2,3 GiB disponibles. ZRAM comparte la memoria física con el resto del sistema.

```bash
free -h
swapon --show
cat /sys/block/zram0/backing_dev
df -h /
```

## 3. Migrar a la microSD desde la propia Raspberry

Con el USB como origen, identifiqué la tarjeta de 20 GB y comprobé el destino antes del particionado. Preparé una primera partición FAT de 512 MiB y una segunda ext4 para la raíz. El procedimiento utilizó dos pasadas de rsync, copió el arranque por separado y actualizó las referencias de fstab y cmdline.txt a los identificadores nuevos.

La verificación de archivos terminó, pero el script detuvo el proceso por una bandera térmica histórica. Conservé el USB y revisé los registros. Tras un intento en el que el equipo no respondió, la placa arrancó con solo la microSD. No se aisló una causa única del intento fallido. El criterio de éxito fue comprobar ambos montajes, Docker, SSH y la alimentación después del arranque.

```bash
findmnt -no SOURCE /
findmnt -no SOURCE /boot/firmware
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
vcgencmd get_throttled
```

El resultado confirmado fue `mmcblk0p2` para la raíz y `mmcblk0p1` para el arranque. El USB quedó apartado.

## 4. Docker y memoria

Instalé los paquetes Debian `docker.io`, `docker-cli` y `docker-compose`. Docker mostraba cero bytes de RAM en todos los contenedores y avisaba de la ausencia de soporte para límites de memoria. El controlador `memory` faltaba en `cgroup.controllers`.

El arranque efectivo incluía `cgroup_disable=memory`. Guardé una copia de `/boot/firmware/cmdline.txt` y añadí `cgroup_enable=memory` al final de su única línea. El parámetro anterior aún puede aparecer en el arranque efectivo. Verifiqué el resultado con el controlador disponible y las métricas de Docker después de reiniciar. Este ajuste habilita la medición y la posibilidad de establecer límites. No asigna un límite individual por contenedor.

```bash
cat /sys/fs/cgroup/cgroup.controllers
sudo docker stats --no-stream
```

## 5. Integrar los servicios

1. Probé [Pi-hole](../services/pihole/README.md) con un cliente antes de ampliar el DNS a la LAN.
2. Preparé un perfil con dirección manual para que el servidor no dependiera de su propio DHCP.
3. Pasé Docker a red del host para Pi-hole y comprobé DNS y DHCP.
4. [Migré a Ethernet](ethernet.md) preservando la IP y preparando una reversión temporal.
5. Conecté [Beszel](../services/beszel/README.md) a su agente y recibí un aviso de prueba.
6. Probé [Tailscale Serve](../services/tailscale/README.md) desde el móvil para los dos servicios web.

El [plan de copias](../backups/README.md) documenta lo que queda por verificar.
