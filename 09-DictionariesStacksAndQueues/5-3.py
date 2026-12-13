translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}
slowo = input("Enter a word")
if slowo in translations:
    print(translations[slowo])
else:
    print("Slowo nie występuje w słowniku")