from googletrans import Translator

translator = Translator()

text = "Hello, how are you?"

translated = translator.translate(text, src='en', dest='kn')

print("English:", text)
print("Kannada:", translated.text)