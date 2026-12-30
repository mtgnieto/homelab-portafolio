# Beszel · Observación del host y los contenedores

[Portada](../../README.md) · [Guía de operación](../../docs/operacion.md)

El Hub escucha en el bucle local, puerto 8090. El agente comparte con el Hub un socket Unix. La interfaz mostró la temperatura y tres contenedores tras vincularlos. Probé la entrega a Telegram. Los umbrales propuestos no se han inventariado como ajustes efectivos.

| Componente | Ruta del host relativa al proyecto | Uso |
|---|---|---|
| Hub | `beszel_data/` | Datos y configuración |
| Agente | `beszel_agent_data/` | Estado del agente |
| Ambos | `beszel_socket/` | Comunicación local, se recrea |
| Agente | `/var/run/docker.sock` | Consulta de métricas de Docker |

## Vinculación que funcionó

1. Levantar el Hub y comprobar la respuesta HTTP local. Si el primer intento se realiza durante el arranque, revisar el registro antes de cambiar puertos.
2. Crear el administrador y seleccionar **Agregar sistema**. Para el campo Host/IP usar `/beszel_socket/beszel.sock`.
3. Guardar la clave pública y el token del agente en un archivo privado fuera de Git. Arrancar el agente y confirmar que llegan métricas.
4. Configurar el canal de notificación en el Hub y enviar una prueba. La URL completa de Telegram contiene el token del bot.

## Riesgos pendientes

El agente tiene acceso al socket de Docker. El sufijo `:ro` del montaje no impide que un cliente de la API solicite operaciones con privilegios. Evaluar un proxy que limite los endpoints. Un monitor externo sería necesario para detectar que toda la placa se ha apagado.

[Instalación](https://beszel.dev/guide/getting-started) · [Acceso al socket](https://beszel.dev/guide/environment-variables) · [Notificaciones](https://beszel.dev/guide/notifications/)
