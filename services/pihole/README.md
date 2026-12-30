# Pi-hole · DNS y DHCP

[Portada](../../README.md) · [Cambio de interfaz](../../docs/ethernet.md)

El router doméstico no ofrecía campos editables para anunciar un DNS alternativo por DHCP. Empecé configurando un único PC. Después habilité DHCP en Pi-hole. El router conserva la salida a Internet y el punto de acceso Wi-Fi.

## Diseño

- Docker en modo de red `host`. La variable `FTLCONF_dns_interface` quedó en `eth0`. Modo DNS observado: `LOCAL`.
- Dirección de servidor manual y fuera del intervalo de concesiones. Revisar que solo haya un servidor DHCP activo antes de replicar el diseño.
- DNS en TCP y UDP 53. DHCP en UDP 67. El panel HTTP escucha en el bucle local, puerto 8080.
- Persistencia de `./etc-pihole` en `/etc/pihole`. Listas StevenBlack y HaGeZi Multi NORMAL. Las listas se solapan y sus tamaños cambian.
- Si un ajuste lo define Compose, editar la fuente del despliegue. Una modificación hecha solo en el contenedor puede perderse.

## Prueba de aceptación desde Windows

```powershell
nslookup google.com
nslookup doubleclick.net
ipconfig /all
```

Comprobar el servidor DNS indicado y la respuesta. En esta instalación el segundo dominio devolvió las direcciones nulas. Una regla puede cambiar con el tiempo. Revisar el registro de consultas para confirmar el motivo de un bloqueo. Para validar DHCP, utilizar un cliente con DNS e IP automáticos y comprobar el servidor que concedió la dirección.

## Compatibilidad con Apple

En un iPhone apareció un aviso de incompatibilidad con Relay Privado. La navegación se recuperó. No se registró la configuración final del interruptor de privacidad. Antes de asumir que una aplicación pasa por Pi-hole, comprobar una consulta de prueba en el registro. Ni el filtrado DNS cubre toda la publicidad ni el acceso remoto al panel cambia el DNS del teléfono.

[Configuración de Pi-hole en Docker](https://docs.pi-hole.net/docker/configuration/)
