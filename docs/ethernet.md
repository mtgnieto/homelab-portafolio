# Mantener la IP del DNS al pasar a Ethernet

[Portada](../README.md) · [Mediciones](../assets/ping.csv) · [Cálculo](../scripts/latencia.py)

**Problema.** El servidor de DNS y DHCP también era el equipo al que accedía por SSH. Cambiar la interfaz podía interrumpir la sesión y dejar a los clientes sin resolución de nombres. Antes de empezar, el cable tenía enlace pero la IP seguía asignada al Wi-Fi.

**Restricciones.** Mantener la misma IP en los clientes. Evitar asignarla a ambas interfaces a la vez. Poder recuperar el acceso sin depender de un nombre DNS.

## Decisión y secuencia

1. Confirmé que la IP manual quedaba fuera del intervalo dinámico de Pi-hole. Guardé la configuración anterior y preparé un perfil Ethernet sin conexión automática.
2. Comprobé que el enlace físico estaba activo. La variable de entorno `FTLCONF_dns_interface` apuntaba a `wlan0`. Había que cambiar la definición de Compose para que el ajuste sobreviviera a la recreación.
3. Preparé una tarea diferida de systemd que, en diez minutos, podía desactivar Ethernet, volver al Wi-Fi y recuperar la configuración de Pi-hole. Ejecuté la transición fuera de la sesión SSH.
4. Desactivé primero el Wi-Fi, activé Ethernet y recreé únicamente Pi-hole con la interfaz `eth0`. La intervención admitía una interrupción breve.
5. Tras reconectar por IP, verifiqué la ruta, la dirección y los puertos. Cancelé la reversión y di prioridad al perfil por cable. Los dos perfiles Wi-Fi quedaron sin conexión automática.
6. Reinicié el equipo y confirmé de nuevo la ruta por cable, la resolución de un dominio permitido y la respuesta de bloqueo. La existencia de un proceso en UDP 67 se comprobó antes del reinicio. Queda por documentar una concesión nueva desde un cliente.

**Qué no se probó.** La reversión automática se canceló tras recuperar el acceso. Su ejecución completa queda pendiente de ensayo. Un temporizador transitorio no protege frente a un corte de corriente.

## Medición reproducible

Desde el PC se enviaron diez pings a la misma IP en cada fase mediante `ping -n 10`. Ambos lotes recibieron las diez respuestas. Solo cambió de forma intencionada el enlace del servidor. Las pruebas tuvieron lugar en momentos distintos y no controlaron interferencias ni actividad de la LAN.

| Enlace del servidor | Mínimo | Mediana | Media aritmética | Máximo |
|---|---:|---:|---:|---:|
| Wi-Fi | 6 ms | 8 ms | 24,7 ms | 177 ms |
| Ethernet | 1 ms | 2 ms | 1,9 ms | 3 ms |

La primera respuesta Wi-Fi de 177 ms eleva la media. Conservé esa muestra y usé la mediana para comparar el valor central. El cálculo parte de los milisegundos enteros impresos por Windows, por eso la media con decimales difiere del resumen de la consola. La medición es de ida y vuelta ICMP. No mide la velocidad de descarga, la latencia DNS ni la disponibilidad mensual.

## Qué haría en una segunda iteración

- Repetir varias series en horas distintas y medir consultas DNS con y sin caché por separado.
- Verificar desde un cliente de prueba quién emite la concesión DHCP y qué DNS recibe.
- Ensayar la recuperación en una réplica aislada antes de otra migración.
