## Actividad Fase1

**¿Cómo interpreta Terraform el cambio de variable?**

Lo que hace es que compara, lee el terraform.tfstae y en esa memoria está que el network era "net1", luego al lerr los archivos .tf.json ve que network debe ser "lab-net"

**¿Qué diferencia hay entre modificar el JSON vs. parchear directamente el recurso?**

Cuyando cambio el JSON terraform ve que la memoria esta desactualizada y propone aplicar el nuevo cambio, aa diferencia de cuando parcheo el recurso me propone revertir ese parche.

**¿Por qué Terraform no recrea todo el recurso, sino que aplica el cambio "in-place"?**

En mi caso si se propuso recrear todo el recurso. Al ejecutar el terraform plan me dió esta salida:

```bash
null_resource.app1: Refreshing state... [id=8223088938162011631]

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
-/+ destroy and then create replacement

Terraform will perform the following actions:

  # null_resource.app1 must be replaced
-/+ resource "null_resource" "app1" {
      ~ id       = "8223088938162011631" -> (known after apply)
      ~ triggers = { # forces replacement
          ~ "network" = "net1" -> "lab-net"
            # (1 unchanged element hidden)
        }
    }

Plan: 1 to add, 0 to change, 1 to destroy.
```

Esto significa que el null_resource esta doseñado para que cualquier cambio en sus triggers fuerze un reemplazo.

**¿Qué pasa si editas directamente main.tf.json en lugar de la plantilla de variables?**

El cambio funcionará temporalmente. Al editar manualmente el main.tf.json terraform plan verá el cambio y lo deja aplicar , el problema es que ese archivo es descartable.

## Fase 3

El script generate_envs.py ignora completamente la carpeta modules/simulated_app, de hecho copia el archivo odules/simulated_app/network.tf.json pero este archivo nunca se usa. En lugar de usar un modulo se esta harcodeando las salidas, tuve que m,odificar la salida para la fase 1 y que coreespondiera a lo esperado. Básicamente las instrucciones de la Fase1 y Fase 3 fallan ya que se pide modificar los archivos pero estos no tienen ningun efecto, para seguir cambiaré el script hardcodearé las salidas para llegar a obtener la salida que se espera.