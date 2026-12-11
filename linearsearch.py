# 805Task3.py
# Standard Algorithms - Linear Search & Counting Occurrences

# Investigate and modify



def getTargetCharacter():
  target = input("Enter the character you are looking for")

  return target

def getCharacters():
  characters = ["Desperate Dan", "Numbskulls", "Dennis the Menace", "Minnie the Minx", "Walter", "Gnasher", "Billy Whizz"]

  return characters



def findCharacterPosition(oneToFind):
  found = False
  foundPosition = -1
  for counter in range(len(characters)):
    if characters[counter] == target:
      foundPosition = counter
      print(target, " was found at position ", foundPosition) 

  return foundPosition

target = getTargetCharacter()
characters = getCharacters()
foundPosition = findCharacterPosition(target)

if foundPosition > -1:
  print("Character was found")
else:
  print("Not found")
  
