

Luego, explique cómo modificaría su diseño si este microservicio tuviera que comunicarse con otro servicio que almacena el historial de cálculos en una base de datos externa.

agregar un ruta de tipo POST, aqui recibe los resultados de la ejecucion del factorial y enviaria toda esta informacion al endpoint que se encarga del historial en el otro microservicio

en esta ruta debemos crear una funcion que gestione la solicitud de reunir la infomracion para el otro microservicio esta se procesa cuando ya hayamos ejecutado /<numero> para tener un resultado.