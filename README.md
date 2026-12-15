# ms-chao-daanrango

Microservicio desarrollado como parte del proyecto final del curso de
Contenedores, Kubernetes y Red Hat OpenShift.

## Descripción

ms-chao es un microservicio desarrollado en Python con Flask que proporciona respuestas
en formato JSON. Se ejecuta dentro de OpenShift y es consumido internamente
por el microservicio ms-hola.

## Tecnologías

- Python 3.12
- Flask
- Docker
- Docker Hub
- Kubernetes
- Red Hat OpenShift
- GitHub Actions

## Endpoints

| Método | Endpoint | Descripción                   |
| ------ | -------- | ----------------------------- |
| GET    | `/`      | Información del microservicio |
| GET    | `/chao`  | Mensaje de despedida          |
| GET    | `/live`  | Estado de salud del servicio  |

Respuesta de `/chao`:

```json
{ "message": "chao" }
```

## Ejecución con Docker

```bash
docker build -t daanrango/ms-chao:latest .
docker run --rm -p 127.0.0.1:8001:8000 daanrango/ms-chao:latest
```

## Configuración en OpenShift

| Parámetro        | Valor          |
| ---------------- | -------------- |
| Proyecto         | daanrango-dev  |
| Deployment       | ms-chao        |
| Service          | ClusterIP      |
| ConfigMap        | ms-chao-config |
| Puerto           | 8000           |
| CPU Request      | 50m            |
| CPU Limit        | 200m           |
| Memory Request   | 64Mi           |
| Memory Limit     | 128Mi          |
| Réplicas mínimas | 1              |
| Réplicas máximas | 3              |
| HPA CPU          | 70%            |
| HPA Memory       | 80%            |
| Liveness Probe   | /live          |

El microservicio no dispone de una Route pública.
La comunicación se realiza mediante el DNS interno de Kubernetes:

```text
http://ms-chao:8000/chao
```

## CI/CD

El pipeline de GitHub Actions se ejecuta automáticamente con cada push
a la rama main.

### Integración continua

- Construcción de la imagen Docker.
- Publicación en Docker Hub.
- Etiquetado mediante el SHA del commit.

### Despliegue continuo

- Autenticación en OpenShift mediante una ServiceAccount.
- Aplicación de los manifiestos Kubernetes.
- Actualización de la imagen del Deployment.
- Verificación del rollout.

## Enlaces

- [Repositorio GitHub](https://github.com/daanrango/ms-chao-daanrango)
- [Docker Hub](https://hub.docker.com/r/daanrango/ms-chao)
- [GitHub Actions](https://github.com/daanrango/ms-chao-daanrango/actions)
- [Microservicio ms-hola](https://github.com/daanrango/ms-hola-daanrango)

## Autor

David Anrango
