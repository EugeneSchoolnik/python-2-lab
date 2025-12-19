from googletrans import Translator, LANGUAGES

# Ініціалізація перекладача
translator = Translator()

def TransLate(text, lang):
    """Переклад тексту на задану мову (код або назва)."""
    try:
        target_code = ""
        lang_lower = lang.lower()
        
        # Перевіряємо, чи lang - це код (напр. 'en') чи назва (напр. 'english')
        if lang_lower in LANGUAGES:
            target_code = lang_lower
        else:
            for code, name in LANGUAGES.items():
                if name.lower() == lang_lower:
                    target_code = code
                    break
        
        if not target_code:
            return "Помилка: Мову не знайдено."

        result = translator.translate(text, dest=target_code)
        return result.text
    except Exception as e:
        return f"Помилка при перекладі: {str(e)}"

def LangDetect(txt):
    """Визначення мови тексту та впевненості (confidence)."""
    try:
        detection = translator.detect(txt)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as e:
        return f"Помилка при визначенні мови: {str(e)}"

def CodeLang(lang):
    """Повертає код за назвою або назву за кодом."""
    lang_lower = lang.lower()
    
    # Якщо введено код (напр. 'en') -> повертаємо назву
    if lang_lower in LANGUAGES:
        return LANGUAGES[lang_lower].capitalize()
    
    # Якщо введено назву (напр. 'English') -> повертаємо код
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower:
            return code
            
    return "Помилка: Код або назву мови не знайдено."

# 2.4. Основна частина програми
if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    target_user_lang = input("Введіть мову для перекладу (назву або код): ")
    
    print("\n--- Результати виконання ---")
    print(f"Текст: {txt}")
    print(LangDetect(txt))
    print(f"Переклад ({target_user_lang}): {TransLate(txt, target_user_lang)}")
    
    # Приклади з умови для перевірки CodeLang
    print(f"CodeLang('En'): {CodeLang('En')}")
    print(f"CodeLang('English'): {CodeLang('English')}")