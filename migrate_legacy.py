import os
import json

print("Iniciando migración de 'legacy/'...")

API_KEY = os.environ.get("MY_API_KEY", "fallback-key-123")
# Leer el archivo legacy 
legacy_config_path = 'legacy/config.cfg'
port = 8080 

try:
    with open(legacy_config_path, 'r') as f:
        for line in f:
            if line.startswith('PORT='):
                port = int(line.split('=')[1].strip())
                print(f"Valor 'PORT' detectado en .cfg: {port}")
except FileNotFoundError:
    print(f"Advertencia: No se encontró {legacy_config_path}. Usando puerto por defecto {port}.")


# Definir la configuración Terraform 

env_name = "migrated_app"
network = "legacy-net"
output_path = os.path.join("environments", env_name)

main_tf = {
    "resource": [
        {
            "null_resource": [
                {
                    env_name: [
                        {
                            "triggers": {
                                "name": env_name,
                                "network": network,
                                "port": port 
                            },
                            "provisioner": [
                                {
                                    "local-exec": {
                                        "command": (
                                            f"echo 'Arrancando servidor "
                                            f"{env_name} en red {network} puerto {port}'"
                                        )
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
    ]
}


network_tf = {
    "variable": [
        {"name": [{"type": "string", "default": env_name}]},
        {"network": [{"type": "string", "default": network}]},
        {"port": [{"type": "number", "default": port}]}
    ]
}


# Escribir los nuevos archivos .tf.json 
os.makedirs(output_path, exist_ok=True)

main_file_path = os.path.join(output_path, "main.tf.json")
with open(main_file_path, "w") as f:
    json.dump(main_tf, f, indent=4)
print(f"Archivo 'main' generado en: {main_file_path}")

network_file_path = os.path.join(output_path, "network.tf.json")
with open(network_file_path, "w") as f:
    json.dump(network_tf, f, indent=4)
print(f"Archivo 'network' generado en: {network_file_path}")

print(f"\n¡Migración completada! Nuevo entorno en '{output_path}'")