import flet as ft
import random

# قاعدة البيانات: 25 سؤالاً مبسطاً عن جينصافوط ومساجدها وحاراتها وتاريخها بدون رموز معطلة
QUESTIONS = [
    {"q": "كم عدد المساجد الرسمية الموجودة حالياً في قرية جينصافوط؟", "options": ["مسجدان", "ثلاثة مساجد", "أربعة مساجد", "خمسة مساجد"], "answer": "أربعة مساجد"},
    {"q": "ما اسم المسجد التاريخي القديم الذي يقع في قلب البلدة القديمة بجينصافوط؟", "options": ["المسجد العمري", "مسجد قطاين السكة", "مسجد عثمان بن عفان", "مسجد أبو بكر الصديق"], "answer": "المسجد العمري"},
    {"q": "ما اسم المسجد المعروف الذي يقع في منطقة اول البلده بقرية جينصافوط؟", "options": ["مسجد قطاين السكة", "المسجد العمري", "مسجد عثمان بن عفان", "مسجد النور"], "answer": "مسجد قطاين السكة"},
    {"q": "أي من المساجد التالية يقع في الحارة ابو سعيد ويؤمّه أهالي جينصافوط يومياً؟", "options": ["مسجد عثمان بن عفان", "مسجد قطاين السكة", "المسجد العمري", "مسجد المرابطين"], "answer": "مسجد عثمان بن عفان"},
    {"q": "ما هو المسجد الشهير الرابع في جينصافوط الذي سمي على اسم أول الخلفاء الراشدين؟", "options": ["مسجد أبو بكر الصديق", "مسجد عثمان بن عفان", "مسجد قطاين السكة", "المسجد العمري"], "answer": "مسجد أبو بكر الصديق"},
    {"q": "ما هي الأكلة الشعبية التراثية القديمه الشهيرة التي يحرص أهالي جينصافوط على طبخها وتوزيعها في الأعراس؟", "options": ["القمحية", "المنسف", "المقلوبة", "المفتول"], "answer": "القمحية"},
    {"q": "تبلغ المساحة الإجمالية التقريبية لأراضي قرية جينصافوط حوالي كم دونم؟", "options": ["حوالي 9300 دونم", "2000 دونم", "500 دونم", "30 ألف دونم"], "answer": "حوالي 9300 دونم"},
    {"q":"ما هي اكثر رياضه يركزون عليها نادي شباب جينصافوط ؟", "options": ["كرة الطائرة","كرة السلة","كرة قدم","كرة يد"], "answer": "كرة الطائرة"}, 
    {"q":"ما هي اشهر زراعه بعد شجره الزيتون؟", "options": ["الزعتر و الحبيبات","شجرة التفاح", "الفقوس", "شجرة الاسكدنيا"], "answer": "الزعتر و الحبيبات"},
    {"q": "في عادات الأعراس القديمة في جينصافوط أين كانت تقام زفة العريس الأساسية؟", "options": ["في ساحة البلدة أو وسط الحارة", "في قاعة مغلقة خارج المحافظة", "في نابلس", "في رام الله"], "answer": "في ساحة البلدة أو وسط الحارة"},
    {"q": "من الذي قام بإعداد وتطوير هذا التطبيق والمسابقة الخاصة بقرية جينصافوط؟", "options": ["مصطفى صبرة", "مطور آخر", "شخص مجهول", "المجلس القروي"], "answer": "مصطفى صبرة"},
    {"q": "في أي محافظة فلسطينية تقع قرية جينصافوط؟", "options": ["قلقيلية", "نابلس", "طولكرم", "سلفيت"], "answer": "قلقيلية"},
    {"q": "ما هي الشجرة المباركة التي تشتهر جينصافوط بزراعتها ويحب أهلها موسم قطافها？", "options": ["شجرة الزيتون", "شجرة النخيل", "شجرة الموز", "شجرة المانجو"], "answer": "شجرة الزيتون"},
    {"q": "كم يبلغ عدد سكان بلده جينصافوط", "options": ["حوالي 3145 نسمة", "حوالي 2,968 نسمة", "حوالي 4165 نسمة", "حوالي 1986 نسمة"], "answer": "حوالي 2,968 نسمة"},
    {"q": "ماذا يطلق أهالي القرية على تجمع الأقارب والجيران واهالي البلد لمساعدة العريس في تجهيزات عرسه؟", "options": ["حمام العريس", "الاجتماع الرسمي", "الورشة التجارية", "الندوة الثقافية"], "answer": "حمام العريس"},
    {"q": "ما هو الشارع الحيوي القريب الذي يربط جينصافوط بمدينتي قلقيلية ونابلس؟", "options": ["شارع 55 الرئيسي", "شارع 60", "شارع الرشيد", "شارع صلاح الدين"], "answer": "شارع 55 الرئيسي"},
    {"q": "أي من القرى التالية تعتبر جارة ملاصقة وقريبة جداً لجينصافوط؟", "options": ["قرية الفندق", "بلدة جيوس", "مدينة جنين", "قرية حبلة"], "answer": "قرية الفندق"},
    {"q": "المسجد العمري التاريخي في قرية جينصافوط لاي عائله تابعه", "options": ["القدومي", "بشير", "صبرة", "عيد"], "answer": "القدومي"},
    {"q": "في حفلات الزفاف بجينصافوط ماذا تسمى السهرة التي تسبق يوم العرس ويكون فيها غناءو افراح؟", "options": ["سهرة الحناء أو الذبح", "حفل التخرج", "الاجتماع السنوي", "المهرجان التجاري"], "answer": "سهرة الحناء أو الذبح"},
    {"q": "ما هي الحرفة اليدوية والصناعية الأساسية التي يعمل بها الكثير من أبناء جينصافوط؟", "options": ["بناء البيوت", "صناعة السيارات", "استخراج النفط", "صناعة الطائرات"], "answer": "بناء البيوت"},
    {"q": "من يتولى إدارة الخدمات اليومية والمشاريع داخل قرية جينصافوط؟", "options": ["مجلس قروي جينصافوط", "بلدية مستقلة معزولة", "شركة سياحية", "إدارة المحافظة مباشرة"], "answer": "مجلس قروي جينصافوط"},
    {"q": "في أي فصل من فصول السنة يخرج أهالي جينصافوط معاً لقطف الزيتون؟", "options": ["فصل الخريف", "فصل الصيف", "فصل الربيع", "فصل الشتاء"], "answer": "فصل الخريف"},
    {"q": "ما هي الجهة القريبة من جينصافوط التي تقع باتجاه مدينة نابلس؟", "options": ["جهة الشرق", "جهة الغرب", "جهة الشمال", "جهة الجنوب"], "answer": "جهة الشرق"},
    {"q": "تضم جينصافوط مدارس و منها مدرسه جينصافوط الاساسيه أين يقع؟", "options": ["امام سوبر ماركت الاصيل", "قرب من عماره ابو الظاهر", "قرب من الدوار", "بجانب معصرة الزيتون الحديثه"], "answer": "امام سوبر ماركت الاصيل"},
    {"q": "اين تتركز اغلب محلات النجاره في بلده جينصافوط", "options": ["عند الدوار", "تقريبا اول البلدة", "في حارة ابو سعيد", "في حارة الشرقية"], "answer": "تقريبا اول البلدة"}
]

def main(page: ft.Page):
    page.title = "من سيربح المليون - جينصافوط"
    page.rtl = True
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK
    
    state = {"current_idx": 0, "score": 0}

    page.bottom_appbar = ft.BottomAppBar(
        content=ft.Row(
            controls=[
                ft.Text(
                    "تم اعداده من قبل مصطفى صبرة 🧠🇵🇸", 
                    size=16, 
                    weight=ft.FontWeight.BOLD,
                    color="yellow"
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        bgcolor="surfacevariant",
        height=60,
    )

    main_view = ft.Column(alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def check_answer(e):
        selected = e.control.data
        current_q = QUESTIONS[state["current_idx"]]
        
        if selected == current_q["answer"]:
            state["score"] += 40000
            state["current_idx"] += 1
            
            if state["current_idx"] < len(QUESTIONS):
                show_question_screen()
            else:
                show_win_screen()
        else:
            show_game_over_screen()

    def start_game(e):
        state["current_idx"] = 0
        state["score"] = 0
        show_question_screen()

    def show_welcome_screen():
        main_view.controls.clear()
        main_view.controls.extend([
            ft.Text("🏆 مسابقة من سيربح المليون", size=32, weight=ft.FontWeight.BOLD, color="gold"),
            ft.Text("طبعة قرية جينصافوط (المساجد والتاريخ والحارات) 🇵🇸", size=18, color="blue200", text_align=ft.TextAlign.CENTER),
            ft.Container(height=20),
            ft.Text("أجب على 25 سؤالاً حقيقياً وسهلاً لأهل البلد لتربح المليون الفخري!", size=16, text_align=ft.TextAlign.CENTER),
            ft.Container(height=30),
            ft.ElevatedButton(content=ft.Text("اضغط هنا لبدء المسابقة 🚀"), on_click=start_game, width=300, height=50)
        ])
        page.update()

    def show_question_screen():
        main_view.controls.clear()
        idx = state["current_idx"]
        current_q = QUESTIONS[idx]
        progress_val = idx / len(QUESTIONS)
        
        main_view.controls.extend([
            ft.Text("💰 رحلة المليون - جينصافوط", size=24, color="gold"),
            ft.ProgressBar(value=progress_val, width=400, color="amber"),
            ft.Text(f"السؤال رقم {idx + 1} من أصل 25 | الرصيد: {state['score']:,} شيكل", size=14),
            ft.Container(height=20),
            ft.Container(
                content=ft.Text(current_q["q"], size=18, weight=ft.FontWeight.W_600, text_align=ft.TextAlign.CENTER),
                padding=20,
                bgcolor="black38",
                border_radius=10,
                width=520
            ),
            ft.Container(height=20),
        ])
        
        shuffled_options = list(QUESTIONS[idx]["options"])
        random.shuffle(shuffled_options)
        
        for opt in shuffled_options:
            main_view.controls.append(
                ft.Column([
                    ft.FilledButton(content=ft.Text(opt), data=opt, on_click=check_answer, width=400, height=45),
                    ft.Container(height=5)
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            )
            
        page.update()

    def show_game_over_screen():
        main_view.controls.clear()
        main_view.controls.extend([
            ft.Text("❌", size=64),
            ft.Text("للأسف، إجابة خاطئة!", size=28, color="red", weight=ft.FontWeight.BOLD),
            ft.Text(f"انتهت اللعبة عند السؤال رقم {state['current_idx'] + 1}", size=18),
            ft.Text(f"رصيدك المحفوظ: {state['score']:,} شيكل", size=20, color="green"),
            ft.Container(height=30),
            ft.ElevatedButton(content=ft.Text("حاول مرة أخرى 🔄"), on_click=start_game, width=200)
        ])
        page.update()

    def show_win_screen():
        main_view.controls.clear()
        main_view.controls.extend([
            ft.Text("🎉", size=64),
            ft.Text("ألف مبروك الفوز الكاسح! 🏆", size=32, color="gold", weight=ft.FontWeight.BOLD),
            ft.Text("لقد أجبت على 25 سؤالاً كاملة بنجاح وأصبحت العمدة الفخري لمعلومات جينصافوط", size=18, text_align=ft.TextAlign.CENTER),
            ft.Text("الجائزة الكبرى: 1,000,000 شيكل الفخرية 💰", size=22, color="green", weight=ft.FontWeight.BOLD),
            ft.Container(height=30),
            ft.ElevatedButton(content=ft.Text("لعب مسابقة جديدة 🔄"), on_click=start_game, width=200)
        ])
        page.update()

    page.add(main_view)
    show_welcome_screen()
ft.app(target=main)

