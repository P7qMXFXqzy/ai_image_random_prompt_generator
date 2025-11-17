from random import choice

class Main_character_class:

    character_complete = []
    use_headwear = None
    use_handwear = None
    qnt_characters = 0
    always_exposure = None
    always_popular_char = None

    def mount_full_character(self):
        chosen = ""
        chosen_boolean = False
        chosen_variables_array = []
        
        try:
            self.read_configurations()

            #set race & body starter part
            chosen = self.choose_random_from_file("races").replace(" ", "_")
            chosen_variables_array = self.choose_many_from_file((chosen + "_body"))
            #Add body details to character array
            for line in chosen_variables_array: 
                self.character_complete.append(line)

            #add popular character
            if (self.always_popular_char == True): chosen_boolean = True
            else: chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                self.character_complete.append(self.choose_random_from_file("popular_characters"))
            
            #Add hair
            if ("human" not in chosen):
                chosen_boolean = choice([True, False])
            else: chosen_boolean = True
            if (chosen_boolean == True):
                chosen_variables_array = self.choose_many_from_file("hair")
                for line in chosen_variables_array: 
                    self.character_complete.append(line)
            
            #add eyes
            chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                chosen_variables_array = self.choose_many_from_file("eyes")
                for line in chosen_variables_array: 
                    self.character_complete.append(line)
            else: self.character_complete.append("closed eyes")

            #Add mouth
            chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                self.character_complete.append(self.choose_random_from_file("mouth"))

            #Overall expression
            chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                self.character_complete.append(self.choose_random_from_file("expressions"))

            #full-body suit
            chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                self.character_complete.append(self.choose_random_from_file("clothing_full_body"))
            else: #common clothes
                #torso
                self.character_complete.append(self.choose_random_from_file("clothing_torso"))
                #legs
                self.character_complete.append(self.choose_random_from_file("clothing_legs"))

            #exposure
            if (self.always_exposure == True): chosen_boolean = True
            else: chosen_boolean = choice([True, False])
            if (chosen_boolean == True): 
                chosen_variables_array = self.choose_many_from_file("exposure")
                for line in chosen_variables_array: 
                    self.character_complete.append(line)

            #headwear
            if (self.use_headwear == True):
                chosen_boolean = choice([True, False])
                if (chosen_boolean == True):
                    chosen_variables_array = self.choose_many_from_file("clothing_head")
                    for line in chosen_variables_array: 
                        self.character_complete.append(line)

            #hands
            if (self.use_handwear == True):
                chosen_boolean = choice([True, False])
                if (chosen_boolean == True):
                    self.character_complete.append(self.choose_random_from_file("clothing_hands"))

            #wrists
            chosen_boolean = choice([True, False])
            if (chosen_boolean == True):
                self.character_complete.append(self.choose_random_from_file("clothing_wrists"))
                
            #position
            chosen_variables_array = self.choose_many_from_file("position")
            for line in chosen_variables_array: 
                self.character_complete.append(line)
            
            #quantity of characters on image
            if (self.qnt_characters != 0): chosen = self.qnt_characters
            else: chosen = choice([1,2,3])
            if (chosen == 1): #solo
                self.character_complete.append(self.choose_random_from_file("solo_actions"))

            elif (chosen == 2): #duo
                chosen_variables_array = self.choose_many_from_file("duo_actions")
                for line in chosen_variables_array: 
                    self.character_complete.append(line)

            else: #3, group actions
                chosen_variables_array = self.choose_many_from_file("group_actions")
                for line in chosen_variables_array: 
                    self.character_complete.append(line)


            #background
            chosen_variables_array = self.choose_many_from_file("background")
            for line in chosen_variables_array: 
                self.character_complete.append(line)

            #camera angle, style and quality adds
            #background
            chosen_variables_array = self.choose_many_from_file("art_styles")
            for line in chosen_variables_array: 
                self.character_complete.append(line)


            return True
            
        except: return False
        
        
        
    def choose_random_from_file(self, file_name):
        open_file = open(".\\modifiers\\" + file_name + ".txt")
        read_text = open_file.read()
        open_file.close()
        variants_array = read_text.split("\n")
        return choice(variants_array).strip()
    
    def choose_many_from_file(self, file_name):
        chosen_variants = []
        chosen_one = ""
        #read content in file and separate lines into array
        open_file = open(".\\modifiers\\" + file_name + ".txt")
        read_text = open_file.read()
        open_file.close()
        variants_array = read_text.split("\n")
        #for each line, separate the commas into array and pick an random value. Not add to array if value is "none"
        for line in variants_array:
            line_content = line.split(",")
            chosen_one = choice(line_content).strip()
            if (chosen_one != "none"): chosen_variants.append(chosen_one)
        return chosen_variants
    
    def read_configurations(self):
        #read content in file and separate lines into array
        open_file = open(".\\modifiers\\configs.txt")
        read_text = open_file.read()
        open_file.close()
        variants_array = read_text.split("\n")
        for line in variants_array:
            if ("use headwear" in line):
                if ("= n" in line): self.use_headwear = False
                else: self.use_headwear = True
            elif ("use handwear" in line):
                if ("= n" in line): self.use_handwear = False
                else: self.use_handwear = True
            elif ("quantity of characters" in line):
                if ("= 1" in line):     self.qnt_characters = 1
                elif ("= 2" in line):   self.qnt_characters = 2
                elif ("= 3" in line):   self.qnt_characters = 3
                else:                   self.qnt_characters = 0
            elif ("always exposure" in line):
                if ("= y" in line): self.always_exposure = True
                else: self.always_exposure = False
            elif ("always use popular characters" in line):
                if ("= y" in line): self.always_popular_char = True
                else: self.always_popular_char = False