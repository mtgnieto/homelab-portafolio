# Homelab en una Raspberry Pi 3 B+

**Redes domésticas · Linux ARM64 · Docker Compose · Monitorización**

¿Cómo mantener el DNS de casa, observar su estado y administrarlo desde fuera con 904 MiB de RAM? Reutilicé una Raspberry Pi 3 B+, trasladé el sistema de un pendrive a una microSD y separé las consultas de la red doméstica del acceso a los paneles de administración.

[Ver el caso técnico](docs/ethernet.md) · [Seguir el montaje](docs/montaje.md) · [Consultar la guía de operación](docs/operacion.md) · [Próximos pasos](ROADMAP.md)

![Red doméstica, servicios de la Raspberry y acceso remoto privado](assets/arquitectura.svg)

## Resultados comprobados

| Decisión | Evidencia | Alcance |
|---|---|---|
| Conectar el servidor por cable | Mediana de ping de 8 a 2 ms | Dos muestras de diez paquetes desde el mismo PC |
| Mover la raíz a microSD | 14 GiB disponibles frente a 2,3 GiB | Lecturas redondeadas de `df -h /` en momentos distintos |
| Habilitar el controlador de memoria | Docker pasó de `0 B / 0 B` a medir 22,52 MiB para Pi-hole | Una lectura después del reinicio |
| Separar los paneles del tráfico doméstico | Ambos paneles abrieron desde el móvil con Tailscale | Prueba manual, sin publicar los paneles mediante Funnel |

La primera consulta DNS de control resolvió un dominio permitido. La consulta a un dominio de publicidad devolvió `0.0.0.0` y `::`. La prueba de Telegram llegó al teléfono. Estas comprobaciones describen el momento de la prueba.

## Qué construí

| Área | Decisión y documentación |
|---|---|
| [Plataforma](docs/montaje.md) | Debian 13 en ARM64, microSD de 20 GB, ZRAM, NetworkManager y cgroups v2 |
| [Pi-hole](services/pihole/README.md) | DNS y DHCP en la LAN. El router sigue siendo la puerta de enlace |
| [Beszel](services/beszel/README.md) | Hub y agente en contenedores, métricas del host y avisos por Telegram |
| [Tailscale](services/tailscale/README.md) | Dos paneles HTTPS privados y OpenSSH para mantenimiento |
| [Recuperación](backups/README.md) | Inventario y plan de pruebas. Automatización pendiente |

## Cómo revisar el proyecto

El [portfolio visual](index.html) funciona sin servidor. Descarga el proyecto y abre `index.html` en un navegador. Los artículos Markdown se pueden leer directamente en GitHub. Para reproducir las estadísticas de latencia con Python 3, ejecuta desde la raíz del proyecto:

```bash
python3 scripts/latencia.py
python3 -m unittest discover -s tests
```

El cálculo usa el [CSV de mediciones](assets/ping.csv) y no envía tráfico. La [lista de revisión](SECURITY.md) explica qué datos se retiraron para compartir el caso. Las direcciones de red, las reservas y las credenciales se conservan fuera del proyecto.

## Límites actuales

La misma placa ejecuta el DNS, el DHCP y el monitor. Si pierde alimentación, no puede enviar una alerta por sí misma. El acceso remoto sigue dependiendo del control de acceso de la red privada. Las copias externas programadas y una restauración de extremo a extremo están pendientes.
