# Historias de Usuario – CRUD de Inventario

## Historia 1: Crear Producto
**Como** usuario  
**Quiero** poder registrar un nuevo producto  
**Para** llevar el control de inventario

### Criterios de Aceptación
- El formulario permite ingresar nombre, precio y cantidad
- El sistema guarda correctamente los datos
- Se muestra el producto en la tabla de inventario

### Criterios de Rechazo
- Si algún campo está vacío, no se debe guardar
- Si el precio o cantidad no son numéricos válidos, se rechaza

---

## Historia 2: Editar Producto
**Como** usuario  
**Quiero** modificar los datos de un producto  
**Para** mantener la información actualizada

### Criterios de Aceptación
- El formulario de edición muestra los datos actuales
- Al guardar, los cambios se reflejan en la lista

### Criterios de Rechazo
- No debe aceptar campos vacíos ni valores inválidos

---

## Historia 3: Eliminar Producto
**Como** usuario  
**Quiero** eliminar un producto que ya no existe  
**Para** mantener el inventario limpio

### Criterios de Aceptación
- Se muestra un botón de "Eliminar"
- Al confirmar, el producto desaparece de la tabla

### Criterios de Rechazo
- Si se cancela la acción, no debe eliminarse nada

---

## Historia 4: Ver Productos
**Como** usuario  
**Quiero** ver la lista de todos los productos  
**Para** conocer el estado actual del inventario

### Criterios de Aceptación
- La tabla muestra nombre, precio y cantidad
- Se actualiza en tiempo real tras crear, editar o eliminar
