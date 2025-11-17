from random import choice, uniform
from pyperclip import copy
from classes.main_character import Main_character_class

main_char_obj = Main_character_class()

def convert_lines_into_array(file_name):
    open_file = open(".\\modifiers\\" + file_name + ".txt")
    read_text = open_file.read()
    open_file.close()
    variants_array = read_text.split("\n")
    return variants_array

def get_file_elements(element):
    content = ""
    with open(".\\modifiers\\" + element + ".txt") as file:
        content = [line.strip() for line in file]
    return content

generated_prompt = ""
found_colors = get_file_elements("colors")
found_objects = get_file_elements("objects")
found_aggressors = get_file_elements("aggressors")
found_animals = get_file_elements("animals")
keep_running = "y"

while (keep_running == "y"):
    keep_running = input("\nGenerate prompt? (y/n)\n")
    if (keep_running == "y"):
        if (main_char_obj.mount_full_character() == True):
            #add character to prompt
            for x in main_char_obj.character_complete:
                generated_prompt += (x + ", ")

            #replace variables after mounting prompt
            while ("(object)" in generated_prompt): generated_prompt = generated_prompt.replace("(object)", choice(found_objects), 1)
            if ("(aggressor)" in generated_prompt): generated_prompt = generated_prompt.replace("(aggressor)", choice(found_aggressors))
            if ("(animal)" in generated_prompt): generated_prompt = generated_prompt.replace("(animal)", choice(found_animals))
            while ("(color)" in generated_prompt): generated_prompt = generated_prompt.replace("(color)", choice(found_colors), 1)

            print("\nPrompt ready.\n")
            copy(generated_prompt)
            print(generated_prompt)
            print("\nCopied to clipboard")
        else: print("\nPrompt generation failed.")
    else: print("\nClosing...")