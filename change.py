import os
import re
from datetime import datetime

def generate_new_header(filename, username):
    """
    Genera la nueva cabecera con el nombre del archivo y el usuario actual,
    asegurando un ancho uniforme de 80 caracteres en cada línea.
    """
    date = datetime.now().strftime("%Y/%m/%d %H:%M:%S")

    # Calcula la cantidad de espacios para alinear el nombre del archivo
    file_display_name = filename
    spaces_after_filename = 44 - len(file_display_name)
    
    # Calcula la cantidad de espacios para el usuario en la línea 'By'
    spaces_after_username = 17 - len(username)
    
    # Calcula la cantidad de espacios para la fecha en la línea 'Created' y 'Updated'
    spaces_after_created = 13 - len(date)
    spaces_after_updated = 13 - len(date)
    
    new_header = f"""/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   {file_display_name}{' ' * spaces_after_filename}       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: {username}  <marvin@42.fr>          {' ' * spaces_after_username}+#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/07/23 14:22:49 by {username} {' ' * spaces_after_username}#+#    #+#             */
/*   Updated: 2025/07/23 14:23:20 by {username}{' ' * spaces_after_username}###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */
"""
    return new_header

def process_files(directory, username):
    """
    Recorre los archivos en el directorio y reemplaza la cabecera.
    """
    # Expresión regular para encontrar la cabecera antigua
    old_header_regex = re.compile(
        r"/\*\s*\*+\s\*\/.*?\/\*\s*\*+\s\*\/", re.DOTALL
    )

    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith((".c", ".h")):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r+') as f:
                        content = f.read()

                        # Eliminar la cabecera antigua
                        new_content = old_header_regex.sub("", content, 1)

                        # Obtener el nombre del archivo
                        filename = os.path.basename(filepath)

                        # Generar la nueva cabecera
                        new_header = generate_new_header(filename, username)

                        # Combinar la nueva cabecera con el resto del contenido
                        final_content = new_header + new_content

                        # Escribir el nuevo contenido en el archivo
                        f.seek(0)
                        f.write(final_content)
                        f.truncate()
                        print(f"Cabecera actualizada en: {filepath}")
                except Exception as e:
                    print(f"No se pudo procesar el archivo {filepath}: {e}")

if __name__ == "__main__":
    # --- PARÁMETROS ---
    # Reemplaza 'tu_usuario_de_42' con tu nombre de usuario
    user = "rmarrero"
    # Reemplaza '.' por la ruta del directorio si no estás en el mismo
    path_to_directory = "."
    
    process_files(path_to_directory, user)