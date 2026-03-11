import mysql.connector
from mysql.connector import Error


def crear_base_datos():
    
    try:
        
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234"
        )
        
        cursor = conexion.cursor()
        
        print("📊 Creando base de datos y tablas...\n")
        
        # Crear base de datos
        
        cursor.execute("DROP DATABASE IF EXISTS envios_db")
        cursor.execute("CREATE DATABASE envios_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
 
        
        # Seleccionar la base de datos
        cursor.execute("USE envios_db")
        
        # Crear tabla de usuarios
        print("2️⃣  Creando tabla 'usuarios'...")
        cursor.execute("""
            CREATE TABLE usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario VARCHAR(255) NOT NULL UNIQUE,
                contraseña VARCHAR(255) NOT NULL,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        
    
        print("3 Creando tabla 'paquetes'...")
        cursor.execute("""
            CREATE TABLE paquetes (
                id VARCHAR(36) PRIMARY KEY,
                guia VARCHAR(50) NOT NULL,
                destino VARCHAR(255) NOT NULL,
                peso DECIMAL(10, 2) NOT NULL,
                estado VARCHAR(50) DEFAULT 'registrado',
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_guia (guia),
                INDEX idx_estado (estado)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        print("   ✓ Tabla 'paquetes' creada\n")
        
        # Crear tabla de tickets de despacho
        print("  Creando tabla 'tickets_despacho'...")
        cursor.execute("""
            CREATE TABLE tickets_despacho (
                id VARCHAR(36) PRIMARY KEY,
                paquete_id VARCHAR(36) NOT NULL,
                numero_ticket VARCHAR(50) NOT NULL UNIQUE,
                estado VARCHAR(50) DEFAULT 'pendiente',
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (paquete_id) REFERENCES paquetes(id),
                INDEX idx_paquete_id (paquete_id),
                INDEX idx_estado (estado)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        

        conexion.commit()
        
        cursor.close()
        conexion.close()
        
    except Error as e:
        print(f"✗ Error creando base de datos: {e}")


if __name__ == "__main__":
    crear_base_datos()
