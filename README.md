# Gestor de Tareas - HazTodo

Aplicación de gestión de tareas realizada en Django como actividad de Bootcamp FullStack Django de Skillnest.
En la aplicación cada usuario puede crear y gestionar una lista de tareas.




# Estructura del Proyecto
La estructura del trabajo está compuesta por el manejo de los datos, un resumen de las vistas utilizadas y el flujo de la aplicación.

## Manejo de datos
Para la gestión de los datos se utiliza una lista de diccionarios, los cuales contienen la información del título, descripción y autor de las tareas. No se utiliza base de datos. Se presenta un ejemplo de la estructura utilizada.
```python
TAREAS  = [
	{'titulo': 'Tarea 1', 'descripcion': 'Descripción de la tarea 1','usuario':None},
	{'titulo': 'Tarea 2', 'descripcion': 'Descripción de la tarea 2','usuario':None},
	{'titulo': 'Tarea 3', 'descripcion': 'Descripción de la tarea 3','usuario':None},
]
```
## Vistas

Las vistas se separan en dos funcionalidades principales, las que corresponden la gestión de las tareas y a la gestión de usuarios.

La gestión de las tareas utiliza las siguientes vistas:

 - lista_tareas: Muestra el listado de todas las tareas creadas por el usuario autenticado.
 - detalle_tarea: Muestra una página con el detalle de la tarea, incluyendo la descripción.
 - agregar_tarea: genera el formulario para que el usuario pueda crear una tarea.
 - eliminar_tarea: Permite al usuario eliminar una tarea creada por él.

Estas vistas requieren de autenticación para ser visitadas. El usuario solo puede interactuar con las tareas que haya creado.

Las vistas de la gestión de usuarios son las siguientes.

 - login_view: Permite al usuario iniciar sesión
 - logout_view: Permite al usuario cerrar sesión

No se encuentra disponible el registro de usuarios, por lo que se realiza en el sitio de administrados.
## Flujo de la aplicación
El proyecto en Django utiliza solo una "app" llamada "tareas" donde se gestionan las tareas y la autenticación de usuario. 
La aplicación muestra una página "home" la que indica que se debe iniciar sesión para utilizar su funcionalidad. Una vez iniciada sesión, el usuario puede crear tareas, ver su detalle y eliminarlas.

# Ejecutar aplicación
Para ejecutar la aplicación desarrollada se deben realizar los siguientes pasos.

 1. Clonar repositorio.
```
  git clone https://github.com/jflevig/EVAMOD6
```
 2. Crear y activar un entorno virtual en la carpeta clonada.
```
  python -m venv venv
  venv/Scripts/activate
```
 3. Descargar Django a través de pip.
```
  pip install django
```
 4. Ejecutar el servidor
```
python manage.py runserver