# Guía de operación e incidencias

[Portada](../README.md)

Comprobaciones de lectura para el equipo que ya está instalado. Ejecutarlas por SSH en la Raspberry. Revisar los resultados localmente y eliminar datos personales antes de compartirlos.

```bash
findmnt -no SOURCE /
df -h /
free -h
vcgencmd measure_temp
vcgencmd get_throttled
ip -br addr
ip route
cat /sys/fs/cgroup/cgroup.controllers
sudo docker ps
sudo docker stats --no-stream
sudo docker exec pihole pihole status
sudo ss -ulpn | grep ':67 '
curl -sS -o /dev/null -w '%{http_code}\\n' http://127.0.0.1:8090/
sudo tailscale serve status
```

| Síntoma observado | Cómo lo acoté | Señal de recuperación |
|---|---|---|
| SSH no encontraba el nombre local | Probé la IP directamente y diferencié un fallo de resolución de un puerto aún cerrado | Conexión SSH establecida |
| La placa no respondió al arrancar con dos medios | Conservé el USB y probé con solo la microSD tras apagar el equipo | Raíz y partición de arranque en la tarjeta |
| Indicador de tensión o temperatura durante la migración | Consulté el registro del arranque y repetí la lectura del firmware | Lectura posterior `0x0`, sin afirmar que el incidente fuera imposible de repetir |
| Docker mostraba cero bytes de RAM | Revisé el controlador disponible y los parámetros de arranque | Aparece `memory` y hay lecturas por contenedor |
| El Hub estaba iniciado pero el puerto aún no respondía | Repetí la consulta HTTP local tras el arranque y revisé los registros | HTTP 200 y agente visible |

## Si los equipos pierden resolución

1. Probar acceso a la Raspberry por IP desde un equipo que conserve su concesión. Distinguir la caída completa del host de un fallo de DNS.
2. Revisar Pi-hole y la interfaz activa. Probar un dominio permitido consultando directamente el servidor y después con el DNS configurado en el cliente.
3. Examinar una concesión DHCP real. No activar un segundo servidor en la misma red para hacer pruebas.
4. Si hay que volver al router, retirar primero el servicio DHCP de Pi-hole o aislar el equipo. Recuperar la configuración previa del router, renovar un cliente y validar antes de extender el cambio.

## Antes de cambiar la red

Conservar la configuración conocida, tener una segunda vía de acceso y dejar preparadas las condiciones de reversión. No reiniciar con una reversión transitoria pendiente. Documentar la prueba desde otro dispositivo.
