# Step 1:
# Create a class called LeetSpeaker in a file called leet_speaker.py
# -	Note: You will not need to create objects from this class. Use class-level data and a static method.
# -	Create a class level dictionary of tuples called LeetTable that will represent the following values:


class LeetSpeaker():
        LeetTable = {
            'a': ('4', '@'),
            'b': ('8', '|3'),
            'c': ('(', '<'),
            'd': ('|)', '[)'),
            'e': ('3', '€'),
            'f': ('|=', 'ph'),
            'g': ('6', '9'),
            'h': ('|-|', '#'),
            'i': ('1', '!'),
            'j': ('_|', '_/'),
            'k': ('|<', '|{'),
            'l': ('1', '|_'),
            'm': ('|\\/|', '/\\/\\'),
            'n': ('|\\|', '/\\/'),
            'o': ('0', '()'),
            'p': ('|*', '|o'),
            'q': ('0_', '(,)'),
            'r': ('|2', '12'),
            's': ('5', '$'),
            't': ('7', '+'),
            'u': ('|_|', '(_)'),
            'v': ('\\/', '|'),
            'w': ('\\/\\/', 'vv'),
            'x': ('><', '}{'),
            'y': ("'/", 'j'),
            'z': ('2', '7_')
        }
        
        @staticmethod
        def translate(text, index):
            if index < 0:
                raise ValueError("negative index not allowed")
            if not isinstance(index, int):
                raise TypeError("integer required for leet conversion")
            
            index = index % 2
            result = []
            
            for char in text:
                lower_char = char.lower()
                if lower_char in LeetSpeaker.LeetTable:
                    result.append(LeetSpeaker.LeetTable[lower_char][index])
                else:
                    result.append(char)
            return ''.join(result)
        



