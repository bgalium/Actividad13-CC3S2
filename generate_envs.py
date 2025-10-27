import os, json
from shutil import copyfile

# Parámetros de ejemplo para N entornos
ENVS = [
    {"name": "local_server_1", "network": "lab-net", "port": 8081},
    {"name": "local_server_2", "network": "net2", "port": 8082},
    {"name": "local_server_3", "network": "net2-peered", "port": 8083},  
    {"name": "local_server_4", "network": "net4", "port": 8084},
    {"name": "local_server_5", "network": "net5", "port": 8085},
    {"name": "local_server_6", "network": "net6", "port": 8086},
    {"name": "local_server_7", "network": "net7", "port": 8087},
    {"name": "local_server_8", "network": "net8", "port": 8088},
    {"name": "local_server_9", "network": "net9", "port": 8089},
    {"name": "local_server_10", "network": "net10", "port": 8090},]

MODULE_DIR = "modules/simulated_app"
OUT_DIR    = "environments"
API_KEY = os.environ.get("MY_API_KEY", "fallback-key-123")

def render_and_write(env):
    env_dir = os.path.join(OUT_DIR, env["name"])
    os.makedirs(env_dir, exist_ok=True)

    # 1) Copia la definición de variables (network.tf.json)
    copyfile(
        os.path.join(MODULE_DIR, "network.tf.json"),
        os.path.join(env_dir, "network.tf.json")
    )

    # 2) Genera main.tf.json solo con recursos
    config = {
        "resource": [
            {
                "null_resource": [
                    {
                        env["name"]: [
                            {
                                "triggers": {
                                    "name":    env["name"],
                                    "network": env["network"],
                                    "port":    env["port"],
                                    "api_key": API_KEY
                                },
                                "provisioner": [
                                    {
                                        "local-exec": {
                                            "command": (
                                                f"echo 'Arrancando servidor "
                                                f"{env['name']} en red {env['network']} puerto {env['port']}'"                                            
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

    with open(os.path.join(env_dir, "main.tf.json"), "w") as fp:
        json.dump(config, fp, sort_keys=True, indent=4)

if __name__ == "__main__":
    # Limpia entornos viejos (si quieres)
    #if os.path.isdir(OUT_DIR):
    #    import shutil
    #    shutil.rmtree(OUT_DIR)

    for env in ENVS:
        render_and_write(env)
    print(f"Generados {len(ENVS)} entornos en '{OUT_DIR}/'")
