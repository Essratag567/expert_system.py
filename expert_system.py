import tkinter as tk
from tkinter import messagebox, ttk

KNOWLEDGE_BASE = {
    "بطء الحاسوب": {
        "question": "حدد الأعراض التي تلاحظها (يمكنك اختيار أكثر من عرض):",
        "options": ["بطء فور التشغيل", "تجمد عند فتح برامج متعددة", "سخونة شديدة وصوت مروحة عالي"],
        "diagnoses": [
            {"symptoms": ["بطء فور التشغيل"], "result": "مشكلة في برامج بدء التشغيل (Startup Apps).", "recommendations": "1. افتح Task Manager.\n2. اذهب إلى Startup وقم بعمل Disable للبرامج الثقيلة."},
            {"symptoms": ["تجمد عند فتح برامج متعددة"], "result": "امتلاء الذاكرة العشوائية (RAM) أو ضعف المعالج.", "recommendations": "1. أغلق التبويبات الزائدة في المتصفح.\n2. فكر في ترقية الذاكرة (RAM)."},
            {"symptoms": ["سخونة شديدة وصوت مروحة عالي"], "result": "ارتفاع حرارة المعالج (CPU Overheating).", "recommendations": "1. نظف مروحة المعالج من الأتربة.\n2. قم بتغيير المعجون الحراري."},
            {"symptoms": ["بطء فور التشغيل", "تجمد عند فتح برامج متعددة"], "result": "تراكم ملفات مؤقتة وضعف مساحة القرص مع استهلاك الرام.", "recommendations": "1. قم بعمل تعليق لبرامج بدء التشغيل.\n2. نظف القرص C فوراً واقفل البرامج الخلفية."}
        ]
    },
    "الاتصال بالإنترنت": {
        "question": "حدد الأعراض الملاحظة على شبكة الإنترنت:",
        "options": ["علامة X حمراء على الشبكة", "متصل ولكن لا يوجد تصفح", "الإشارة ضعيفة وتنقطع"],
        "diagnoses": [
            {"symptoms": ["علامة X حمراء على الشبكة"], "result": "كابل الشبكة مفصول أو كارت الواي فاي مغلق.", "recommendations": "1. تأكد من توصيل الكابل بجهازك وبالراوتر.\n2. تفعيل زر الواي فاي في اللاب توب."},
            {"symptoms": ["متصل ولكن لا يوجد تصفح"], "result": "مشكلة في إعدادات IP أو خادم DNS.", "recommendations": "1. أعد تشغيل الراوتر.\n2. افتح CMD واكتب: ipconfig /flushdns"},
            {"symptoms": ["الإشارة ضعيفة وتنقطع"], "result": "تداخل في الإشارة أو بعد عن الراوتر.", "recommendations": "1. اقترب من الراوتر.\n2. غير قناة البث (Channel) من إعدادات الراوتر."}
        ]
    },
    "تعطل برنامج": {
        "question": "حدد أعراض تعطل البرمجيات:",
        "options": ["خطأ ملفات DLL ناقصة", "يتجمد البرنامج تماماً", "لا يفتح نهائياً عند الضغط"],
        "diagnoses": [
            {"symptoms": ["خطأ ملفات DLL ناقصة"], "result": "فقدان ملفات النظام المساعدة.", "recommendations": "1. ثبت حزمة Microsoft Visual C++ Redistributable.\n2. حدّث نظام الويندوز."},
            {"symptoms": ["يتجمد البرنامج تماماً"], "result": "استهلاك كامل لموارد الجهاز.", "recommendations": "1. اضغط Ctrl+Shift+Esc لفتح Task Manager.\n2. اختر البرنامج واضغط End Task."},
            {"symptoms": ["لا يفتح نهائياً عند الضغط"], "result": "ملفات تشغيل تالفة أو محظورة.", "recommendations": "1. جرب تشغيل البرنامج كمسؤول (Run as Administrator).\n2. تأكد من جدار الحماية."}
        ]
    },
    "الطابعة": {
        "question": "حدد المشاكل التي تظهر في الطابعة:",
        "options": ["لا تستجيب ولا تظهر بالقائمة", "الأوراق بيضاء أو الحبر باهت", "الورق يعلق بالداخل"],
        "diagnoses": [
            {"symptoms": ["لا تستجيب ولا تظهر بالقائمة"], "result": "مشكلة كابل أو تعريف الطابعة.", "recommendations": "1. تأكد من كابل USB.\n2. حدّث تعريف الطابعة من Device Manager."},
            {"symptoms": ["الأوراق بيضاء أو الحبر باهت"], "result": "نفاد الحبر أو جفاف الرأس.", "recommendations": "1. افحص مستوى خراطيش الحبر.\n2. قم بعمل تنظيف لرأس الطابعة Head Cleaning."},
            {"symptoms": ["الورق يعلق بالداخل"], "result": "حشر ورق ميكانيكي (Paper Jam).", "recommendations": "1. أوقف الطابعة فوراً.\n2. اسحب الورقة العالقة ببطء شديد باتجاه خروج الورق."}
        ]
    },
    "انخفاض مساحة التخزين": {
        "question": "حدد مساحات التخزين الممتلئة:",
        "options": ["قرص النظام C لونه أحمر", "الأقراص الأخرى ممتلئة"],
        "diagnoses": [
            {"symptoms": ["قرص النظام C لونه أحمر"], "result": "تراكم ملفات التحديثات والمؤقتات.", "recommendations": "1. ابحث عن Disk Cleanup وشغله للقرص C.\n2. فعّل ميزة Storage Sense."},
            {"symptoms": ["الأقراص الأخرى ممتلئة"], "result": "ملفات شخصية ضخمة متراكمة.", "recommendations": "1. انقل الملفات الكبيرة لهارد خارجي.\n2. استخدم برنامج WinDirStat لحصر المساحات."}
        ]
    },
    "أعطال الشاشة والرسوميات": {
        "question": "حدد أعراض مشكلة الشاشة (يمكن اختيار أكثر من عرض):",
        "options": ["الشاشة ترمش وتومض باستمرار", "ظهور خطوط ملونة أفقية أو عمودية", "ألوان الشاشة باهتة أو غير طبيعية"],
        "diagnoses": [
            {"symptoms": ["الشاشة ترمش وتومض باستمرار"], "result": "عطل في تعريف كارت الشاشة أو معدل التحديث.", "recommendations": "1. قم بتحديث تعريف كارت الشاشة (Display Driver).\n2. تأكد من تثبيت كابل الشاشة بدقة."},
            {"symptoms": ["ظهور خطوط ملونة أفقية أو عمودية"], "result": "مشكلة في كابل البيانات الداخلي (Flex Cable) أو تلف الشاشة.", "recommendations": "1. اختبر الجهاز على شاشة خارجية.\n2. إذا اختفت الخطوط، يجب صيانة أو تغيير شاشة اللاب توب."},
            {"symptoms": ["ألوان الشاشة باهتة أو غير طبيعية"], "result": "إعدادات الألوان خاطئة أو تلف مغناطيسي.", "recommendations": "1. اذهب لإعدادات العرض واعمل Reset للألوان.\n2. تأكد من عدم وجود سماعات أو مغناطيس قرب الشاشة."},
            {"symptoms": ["الشاشة ترمش وتومض باستمرار", "ظهور خطوط ملونة أفقية أو عمودية"], "result": "تلف شريحة المعالج الرسومي (GPU) بسبب الحرارة.", "recommendations": "1. توقف عن الألعاب فوراً لتبريد الجهاز.\n2. قد يحتاج كارت الشاشة لإعادة لحام في مركز صيانة."}
        ]
    },
    "مشاكل الصوت": {
        "question": "حدد الأعراض الخاصة بجهاز الصوت والوسائط:",
        "options": ["لا يوجد صوت نهائياً", "الصوت به وشوشة وتقطيع عالي", "السماعة الخارجية لا تعمل عند توصيلها"],
        "diagnoses": [
            {"symptoms": ["لا يوجد صوت نهائياً"], "result": "تعريف الصوت مفقود أو مخرج الصوت معطل برمجياً.", "recommendations": "1. اضغط كليك يمين على أيقونة الصوت وتأكد من عدم تفعيل Mute.\n2. اذهب إلى Device Manager وأعد تثبيت تعريف الصوت."},
            {"symptoms": ["الصوت به وشوشة وتقطيع عالي"], "result": "تداخل كهربائي أو تلف في غشاء السماعة الداخلية.", "recommendations": "1. جرب خفض مستوى الصوت لـ 80%.\n2. تأكد من عدم توصيل شاحن تجاري يسبب تداخلاً كهربائياً."},
            {"symptoms": ["السماعة الخارجية لا تعمل عند توصيلها"], "result": "عطل في منفذ الصوت الميكانيكي (Audio Jack).", "recommendations": "1. تأكد من إدخل الجاك بالكامل في المنفذ الصحيح.\n2. غير السماعة للتأكد من سلامة السلك الخارجي."}
        ]
    },
    "لوحة المفاتيح والماوس": {
        "question": "حدد أعطال وحدات الإدخال الحالية:",
        "options": ["بعض أزرار الكيبورد لا تكتب", "مؤشر الماوس يتجمد ولا يتحرك", "الكيبورد يكتب حروفاً مكررة تلقائياً"],
        "diagnoses": [
            {"symptoms": ["بعض أزرار الكيبورد لا تكتب"], "result": "تراكم أتربة تحت الأزرار أو تلف المسارات الداخلية.", "recommendations": "1. استخدم بخاخ الهواء المضغوط لتنظيف ما تحت الأزرار.\n2. جرب كيبورد USB خارجي للتأكد من العطل الميكانيكي."},
            {"symptoms": ["مؤشر الماوس يتجمد ولا يتحرك"], "result": "عطل في منفذ USB أو تعليق في دالة التتبع.", "recommendations": "1. قم بتوصيل الماوس في منفذ USB آخر خلفي.\n2. نظف الحساس السفلي للماوس (Optical Sensor)."},
            {"symptoms": ["الكيبورد يكتب حروفاً مكررة تلقائياً"], "result": "تعليق ميكانيكي للزر أو رطوبة بالداخل.", "recommendations": "1. اضغط على الزر المتأثر بقوة عدة مرات لفك التعليق.\n2. اترك الجهاز يجف تماماً إذا تعرض لرطوبة مسبقة."}
        ]
    },
    "الحماية والفيروسات": {
        "question": "حدد المؤشرات الأمنية الملاحظة على النظام:",
        "options": ["ظهور نوافذ إعلانية منبثقة بشكل غريب", "ملفات شخصية اختفت أو تحولت لاختصارات", "برنامج الأنتي فيروس مغلق ولا يفتح"],
        "diagnoses": [
            {"symptoms": ["ظهور نوافذ إعلانية منبثقة بشكل غريب"], "result": "إصابة الجهاز برمجيات إعلانية خبيثة (Adware).", "recommendations": "1. قم بتحميل برنامج Malwarebytes واعمل فحص كامل.\n2. احذف الإضافات الغريبة من متصفح كروم."},
            {"symptoms": ["ملفات شخصية اختفت أو تحولت لاختصارات"], "result": "إصابة بفيروس الشورت كت الشهير (Shortcut Virus).", "recommendations": "1. لا تفتح الاختصارات.\n2. افتح CMD واكتب الأمر: attrib -h -r -s /s /d g:*.* (مع تغيير g لحرف فلاشك)."},
            {"symptoms": ["برنامج الأنتي فيروس مغلق ولا يفتح"], "result": "فيروس قوي قام بتعطيل منظومة الحماية الدفاعية للنظام.", "recommendations": "1. قم بتشغيل الجهاز في الوضع الآمن (Safe Mode).\n2. استخدم أداة فحص محمولة مثل Kaspersky Virus Removal Tool."}
        ]
    }
}


# --- 2. واجهة المستخدم ومحرك الاستدلال (UI & Inference Engine) ---
class ExpertSystemApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 النظام الخبير الذكي | تشخيص أعطال الحاسوب")
        self.root.geometry("820x700")
        self.root.minsize(760, 650)
        self.root.minsize(600, 550)
        self.bg = "#F4F7FB"
        self.primary = "#163A5F"
        self.secondary = "#1F6AA5"
        self.accent = "#19A974"
        self.warning = "#F39C12"
        self.danger = "#D64545"
        self.card = "#FFFFFF"
        self.text = "#243447"
        self.muted = "#667788"
        self.border = "#D9E2EC"
        self.root.configure(bg=self.bg)

        self.title_font = ("Tajawal", 20, "bold")
        self.subtitle_font = ("Tajawal", 13, "bold")
        self.text_font = ("Tajawal", 11)
        self.small_font = ("Tajawal", 9)

        self.app_shortcut = "ESCP"
        self.username_correct = "admin"
        self.password_correct = "admin123"

        self.create_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_screen(self):
        self.clear_screen()

        header = tk.Frame(self.root, bg=self.primary, height=92)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🧠  النظام الخبير الذكي",
            font=("Tajawal", 23, "bold"),
            bg=self.primary, fg="white"
        ).pack(pady=(14, 2))

        tk.Label(
            header, text="Expert System • Computer Troubleshooting",
            font=("Arial", 10, "bold"),
            bg=self.primary, fg="#BFD7EA"
        ).pack()

        card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        card.pack(padx=70, pady=42, fill="both", expand=True)

        # شعار بسيط مرسوم بالـ Canvas
        canvas = tk.Canvas(
            card, width=150, height=105, bg=self.card,
            bd=0, highlightthickness=0
        )
        canvas.pack(pady=(28, 5))
        canvas.create_rectangle(32, 12, 118, 70, fill=self.primary,
                                outline=self.secondary, width=3)
        canvas.create_rectangle(18, 70, 132, 82, fill="#AAB7C4",
                                outline="#8796A5", width=2)
        canvas.create_rectangle(62, 82, 88, 88, fill="#8796A5",
                                outline="#8796A5")
        canvas.create_oval(54, 25, 96, 67, outline="#42A5F5", width=3)
        canvas.create_line(75, 21, 75, 71, fill=self.accent, width=2)
        canvas.create_line(49, 46, 101, 46, fill=self.accent, width=2)

        tk.Label(
            card, text="بوابة تسجيل الدخول",
            font=self.title_font, bg=self.card, fg=self.primary
        ).pack(pady=(2, 4))

        tk.Label(
            card, text="نظام ذكي لتحليل الأعراض واقتراح أسباب الأعطال",
            font=self.text_font, bg=self.card, fg=self.muted
        ).pack(pady=(0, 22))

        form = tk.Frame(card, bg=self.card)
        form.pack()

        tk.Label(form, text="اسم المستخدم  |  Username",
                 font=self.text_font, bg=self.card, fg=self.text).pack()
        self.entry_user = tk.Entry(
            form, font=self.text_font, width=30, justify="center",
            relief="solid", bd=1
        )
        self.entry_user.pack(pady=(5, 13), ipady=6)
        self.entry_user.insert(0, "admin")

        tk.Label(form, text="كلمة المرور  |  Password",
                 font=self.text_font, bg=self.card, fg=self.text).pack()
        self.entry_pass = tk.Entry(
            form, font=self.text_font, width=30, show="*",
            justify="center", relief="solid", bd=1
        )
        self.entry_pass.pack(pady=(5, 18), ipady=6)
        self.entry_pass.insert(0, "admin123")

        tk.Button(
            form, text="🔐  تسجيل الدخول",
            font=("Tajawal", 11, "bold"),
            bg=self.accent, fg="white", activebackground="#148A5E",
            activeforeground="white", bd=0, padx=55, pady=11,
            cursor="hand2", command=self.verify_login
        ).pack()

        tk.Label(
            card, text="ESCP  •  Intelligent Computer Troubleshooting",
            font=("Arial", 8), bg=self.card, fg="#9AA8B5"
        ).pack(side="bottom", pady=14)

    def verify_login(self):
        user = self.entry_user.get().strip()
        password = self.entry_pass.get()

        if user == self.username_correct and password == self.password_correct:
            messagebox.showinfo("نجاح", "تم تسجيل الدخول بنجاح! مرحباً بك.")
            self.root.unbind("<Return>")
            self.create_welcome_screen()
        else:
            messagebox.showerror(
                "خطأ",
                "اسم المستخدم أو كلمة المرور غير صحيحة!"
            )

    def create_welcome_screen(self):
        self.clear_screen()

        header = tk.Frame(self.root, bg=self.primary, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🧠 النظام الخبير الذكي لتشخيص أعطال الحاسوب",
            font=self.title_font, bg=self.primary, fg="white"
        ).pack(pady=(17, 4))
        tk.Label(
            header, text="اختر نوع المشكلة لبدء عملية الاستدلال الذكي",
            font=self.text_font, bg=self.primary, fg="#C9DDED"
        ).pack()

        card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        card.pack(padx=85, pady=45, fill="x")

        tk.Label(
            card, text="مرحباً بك 👋",
            font=("Tajawal", 24, "bold"),
            bg=self.card, fg=self.primary
        ).pack(pady=(30, 6))

        tk.Label(
            card,
            text="النظام يحلل الأعراض المدخلة ويقارنها بقاعدة المعرفة للوصول إلى تشخيص مناسب.",
            font=self.text_font, bg=self.card, fg=self.muted,
            wraplength=600, justify="center"
        ).pack(pady=(0, 25))

        tk.Label(
            card, text="🛠  التصنيف الرئيسي للمشكلة",
            font=self.subtitle_font, bg=self.card, fg=self.text
        ).pack(pady=5)

        self.category_var = tk.StringVar()
        combo_categories = ttk.Combobox(
            card, textvariable=self.category_var,
            values=list(KNOWLEDGE_BASE.keys()),
            font=self.text_font, state="readonly", width=42
        )
        combo_categories.pack(pady=12, ipady=5)
        combo_categories.bind("<<ComboboxSelected>>", lambda e: None)

        tk.Button(
            card, text="ابدأ التشخيص  ➜",
            font=("Tajawal", 12, "bold"),
            bg=self.secondary, fg="white",
            activebackground="#15547F", activeforeground="white",
            bd=0, padx=45, pady=11, cursor="hand2",
            command=self.go_to_diagnostic_screen
        ).pack(pady=(12, 30))

        footer = tk.Label(
            self.root,
            text="✓ قاعدة معرفة  |  ✓ استدلال بالأعراض  |  ✓ توصيات عملية",
            font=("Tajawal", 9, "bold"), bg=self.bg, fg=self.accent
        )
        footer.pack(pady=5)

    def go_to_diagnostic_screen(self):
        self.selected_category = self.category_var.get()
        if not self.selected_category:
            messagebox.showwarning("تنبيه", "الرجاء اختيار تصنيف المشكلة أولاً!")
            return

        self.clear_screen()
        category_data = KNOWLEDGE_BASE[self.selected_category]

        header = tk.Frame(self.root, bg=self.primary, height=88)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text=f"🔎 التشخيص: {self.selected_category}",
            font=self.title_font, bg=self.primary, fg="white"
        ).pack(pady=22)

        tk.Label(
            self.root, text=category_data["question"],
            font=self.subtitle_font, bg=self.bg, fg=self.secondary,
            wraplength=680, justify="center"
        ).pack(pady=(28, 20))

        options_card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        options_card.pack(padx=80, fill="x")

        self.checkbox_vars = {}
        for option in category_data["options"]:
            var = tk.BooleanVar(value=False)
            self.checkbox_vars[option] = var
            chk = tk.Checkbutton(
                options_card, text="  " + option, variable=var,
                font=self.text_font, bg=self.card, fg=self.text,
                activebackground=self.card, activeforeground=self.secondary,
                selectcolor="#E8F3FA", anchor="w", justify="left",
                padx=12, pady=9
            )
            chk.pack(anchor="w", fill="x", padx=20)

        btn_frame = tk.Frame(self.root, bg=self.bg)
        btn_frame.pack(pady=32)

        tk.Button(
            btn_frame, text="‹  السابق",
            font=self.text_font, bg="#8A99A8", fg="white",
            activebackground="#6F7D8A", bd=0, padx=25, pady=9,
            cursor="hand2", command=self.create_welcome_screen
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame, text="🧠  تحليل وتشخيص",
            font=("Tajawal", 11, "bold"),
            bg=self.accent, fg="white",
            activebackground="#148A5E", bd=0, padx=30, pady=9,
            cursor="hand2", command=self.show_results_screen
        ).pack(side="right", padx=10)

        tk.Label(
            self.root,
            text="اختر عرضاً واحداً أو أكثر للحصول على نتيجة أدق.",
            font=self.small_font, bg=self.bg, fg=self.muted
        ).pack()

    def show_results_screen(self):
        selected_symptoms = [
            symptom for symptom, var in self.checkbox_vars.items() if var.get()
        ]

        if not selected_symptoms:
            messagebox.showwarning(
                "تنبيه", "الرجاء تحديد عرض واحد على الأقل لتشخيصه برمجياً!"
            )
            return

        diagnoses_list = KNOWLEDGE_BASE[self.selected_category]["diagnoses"]

        # اختيار التشخيص الذي يغطي أكبر عدد من الأعراض المختارة.
        best_item = None
        best_score = 0
        exact = False

        for item in diagnoses_list:
            item_symptoms = set(item["symptoms"])
            selected_set = set(selected_symptoms)

            if item_symptoms == selected_set:
                best_item = item
                exact = True
                break

            score = len(item_symptoms.intersection(selected_set))
            if score > best_score:
                best_score = score
                best_item = item

        if best_item and best_score > 0:
            final_result = best_item["result"]
            final_recs = best_item["recommendations"]
            if not exact:
                final_result = "تشخيص تقريبي: " + final_result
        else:
            final_result = "لم يتم العثور على تشخيص مطابق للأعراض المحددة."
            final_recs = (
                "نوصي بفحص مكونات الجهاز بشكل منفصل أو اختيار أعراض "
                "أكثر تحديداً من القائمة."
            )

        self.clear_screen()

        header = tk.Frame(self.root, bg=self.primary, height=88)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="📋 تقرير التشخيص الذكي",
            font=self.title_font, bg=self.primary, fg="white"
        ).pack(pady=22)

        status_color = self.accent if exact else self.warning

        tk.Label(
            self.root, text=f"المشكلة: {self.selected_category}",
            font=self.subtitle_font, bg=self.bg, fg=self.muted
        ).pack(pady=(22, 8))

        result_card = tk.Frame(
            self.root, bg=self.card, highlightbackground=status_color,
            highlightthickness=2
        )
        result_card.pack(padx=65, fill="x")

        tk.Label(
            result_card, text="🎯 النتيجة المكتشفة",
            font=("Tajawal", 13, "bold"),
            bg=self.card, fg=status_color
        ).pack(pady=(18, 8))

        tk.Label(
            result_card, text=final_result,
            font=("Tajawal", 13, "bold"),
            bg="#F5F9FC", fg=self.primary,
            wraplength=650, justify="center", padx=20, pady=15
        ).pack(padx=20, pady=(0, 18), fill="x")

        tk.Label(
            self.root, text="💡 التوصيات والحلول المقترحة",
            font=("Tajawal", 13, "bold"),
            bg=self.bg, fg=self.accent
        ).pack(pady=(22, 8))

        text_rec = tk.Text(
            self.root, font=self.text_font, width=70, height=7,
            bg=self.card, fg=self.text, relief="solid", bd=1,
            padx=15, pady=12, wrap="word"
        )
        text_rec.insert(tk.END, final_recs)
        text_rec.config(state="disabled")
        text_rec.pack(padx=65, fill="x")

        btn_frame = tk.Frame(self.root, bg=self.bg)
        btn_frame.pack(pady=24)

        tk.Button(
            btn_frame, text="🔄  تشخيص مشكلة جديدة",
            font=("Tajawal", 11, "bold"),
            bg=self.secondary, fg="white",
            activebackground="#15547F", bd=0, padx=30, pady=10,
            cursor="hand2", command=self.create_welcome_screen
        ).pack(side="left", padx=8)

        tk.Button(
            btn_frame, text="🚪  تسجيل خروج",
            font=self.text_font, bg="#8A99A8", fg="white",
            activebackground="#6F7D8A", bd=0, padx=25, pady=10,
            cursor="hand2", command=self.create_login_screen
        ).pack(side="left", padx=8)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_screen(self):
        self.clear_screen()

        header = tk.Frame(self.root, bg=self.primary, height=92)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🧠  النظام الخبير الذكي",
            font=("Tajawal", 23, "bold"),
            bg=self.primary, fg="white"
        ).pack(pady=(14, 2))

        tk.Label(
            header, text="Expert System • Computer Troubleshooting",
            font=("Arial", 10, "bold"),
            bg=self.primary, fg="#BFD7EA"
        ).pack()

        card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        card.pack(padx=70, pady=42, fill="both", expand=True)

        # شعار بسيط مرسوم بالـ Canvas
        canvas = tk.Canvas(
            card, width=150, height=105, bg=self.card,
            bd=0, highlightthickness=0
        )
        canvas.pack(pady=(28, 5))
        canvas.create_rectangle(32, 12, 118, 70, fill=self.primary,
                                outline=self.secondary, width=3)
        canvas.create_rectangle(18, 70, 132, 82, fill="#AAB7C4",
                                outline="#8796A5", width=2)
        canvas.create_rectangle(62, 82, 88, 88, fill="#8796A5",
                                outline="#8796A5")
        canvas.create_oval(54, 25, 96, 67, outline="#42A5F5", width=3)
        canvas.create_line(75, 21, 75, 71, fill=self.accent, width=2)
        canvas.create_line(49, 46, 101, 46, fill=self.accent, width=2)

        tk.Label(
            card, text="بوابة تسجيل الدخول",
            font=self.title_font, bg=self.card, fg=self.primary
        ).pack(pady=(2, 4))

        tk.Label(
            card, text="نظام ذكي لتحليل الأعراض واقتراح أسباب الأعطال",
            font=self.text_font, bg=self.card, fg=self.muted
        ).pack(pady=(0, 22))

        form = tk.Frame(card, bg=self.card)
        form.pack()

        tk.Label(form, text="اسم المستخدم  |  Username",
                 font=self.text_font, bg=self.card, fg=self.text).pack()
        self.entry_user = tk.Entry(
            form, font=self.text_font, width=30, justify="center",
            relief="solid", bd=1
        )
        self.entry_user.pack(pady=(5, 13), ipady=6)
        self.entry_user.insert(0, "admin")

        tk.Label(form, text="كلمة المرور  |  Password",
                 font=self.text_font, bg=self.card, fg=self.text).pack()
        self.entry_pass = tk.Entry(
            form, font=self.text_font, width=30, show="*",
            justify="center", relief="solid", bd=1
        )
        self.entry_pass.pack(pady=(5, 18), ipady=6)
        self.entry_pass.insert(0, "admin123")

        tk.Button(
            form, text="🔐  تسجيل الدخول",
            font=("Tajawal", 11, "bold"),
            bg=self.accent, fg="white", activebackground="#148A5E",
            activeforeground="white", bd=0, padx=55, pady=11,
            cursor="hand2", command=self.verify_login
        ).pack()

        tk.Label(
            card, text="ESCP  •  Intelligent Computer Troubleshooting",
            font=("Arial", 8), bg=self.card, fg="#9AA8B5"
        ).pack(side="bottom", pady=14)

    def verify_login(self):
        user = self.entry_user.get().strip()
        password = self.entry_pass.get()

        if user == self.username_correct and password == self.password_correct:
            messagebox.showinfo("نجاح", "تم تسجيل الدخول بنجاح! مرحباً بك.")
            self.root.unbind("<Return>")
            self.create_welcome_screen()
        else:
            messagebox.showerror(
                "خطأ",
                "اسم المستخدم أو كلمة المرور غير صحيحة!"
            )

    def create_welcome_screen(self):
        self.clear_screen()

        header = tk.Frame(self.root, bg=self.primary, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🧠 النظام الخبير الذكي لتشخيص أعطال الحاسوب",
            font=self.title_font, bg=self.primary, fg="white"
        ).pack(pady=(17, 4))
        tk.Label(
            header, text="اختر نوع المشكلة لبدء عملية الاستدلال الذكي",
            font=self.text_font, bg=self.primary, fg="#C9DDED"
        ).pack()

        card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        card.pack(padx=85, pady=45, fill="x")

        tk.Label(
            card, text="مرحباً بك 👋",
            font=("Tajawal", 24, "bold"),
            bg=self.card, fg=self.primary
        ).pack(pady=(30, 6))

        tk.Label(
            card,
            text="النظام يحلل الأعراض المدخلة ويقارنها بقاعدة المعرفة للوصول إلى تشخيص مناسب.",
            font=self.text_font, bg=self.card, fg=self.muted,
            wraplength=600, justify="center"
        ).pack(pady=(0, 25))

        tk.Label(
            card, text="🛠  التصنيف الرئيسي للمشكلة",
            font=self.subtitle_font, bg=self.card, fg=self.text
        ).pack(pady=5)

        self.category_var = tk.StringVar()
        combo_categories = ttk.Combobox(
            card, textvariable=self.category_var,
            values=list(KNOWLEDGE_BASE.keys()),
            font=self.text_font, state="readonly", width=42
        )
        combo_categories.pack(pady=12, ipady=5)
        combo_categories.bind("<<ComboboxSelected>>", lambda e: None)

        tk.Button(
            card, text="ابدأ التشخيص  ➜",
            font=("Tajawal", 12, "bold"),
            bg=self.secondary, fg="white",
            activebackground="#15547F", activeforeground="white",
            bd=0, padx=45, pady=11, cursor="hand2",
            command=self.go_to_diagnostic_screen
        ).pack(pady=(12, 30))

        footer = tk.Label(
            self.root,
            text="✓ قاعدة معرفة  |  ✓ استدلال بالأعراض  |  ✓ توصيات عملية",
            font=("Tajawal", 9, "bold"), bg=self.bg, fg=self.accent
        )
        footer.pack(pady=5)

    def go_to_diagnostic_screen(self):
        self.selected_category = self.category_var.get()
        if not self.selected_category:
            messagebox.showwarning("تنبيه", "الرجاء اختيار تصنيف المشكلة أولاً!")
            return

        self.clear_screen()
        category_data = KNOWLEDGE_BASE[self.selected_category]

        header = tk.Frame(self.root, bg=self.primary, height=88)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text=f"🔎 التشخيص: {self.selected_category}",
            font=self.title_font, bg=self.primary, fg="white"
        ).pack(pady=22)

        tk.Label(
            self.root, text=category_data["question"],
            font=self.subtitle_font, bg=self.bg, fg=self.secondary,
            wraplength=680, justify="center"
        ).pack(pady=(28, 20))

        options_card = tk.Frame(
            self.root, bg=self.card, highlightbackground=self.border,
            highlightthickness=1
        )
        options_card.pack(padx=80, fill="x")

        self.checkbox_vars = {}
        for option in category_data["options"]:
            var = tk.BooleanVar(value=False)
            self.checkbox_vars[option] = var
            chk = tk.Checkbutton(
                options_card, text="  " + option, variable=var,
                font=self.text_font, bg=self.card, fg=self.text,
                activebackground=self.card, activeforeground=self.secondary,
                selectcolor="#E8F3FA", anchor="w", justify="left",
                padx=12, pady=9
            )
            chk.pack(anchor="w", fill="x", padx=20)

        btn_frame = tk.Frame(self.root, bg=self.bg)
        btn_frame.pack(pady=32)

        tk.Button(
            btn_frame, text="‹  السابق",
            font=self.text_font, bg="#8A99A8", fg="white",
            activebackground="#6F7D8A", bd=0, padx=25, pady=9,
            cursor="hand2", command=self.create_welcome_screen
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame, text="🧠  تحليل وتشخيص",
            font=("Tajawal", 11, "bold"),
            bg=self.accent, fg="white",
            activebackground="#148A5E", bd=0, padx=30, pady=9,
            cursor="hand2", command=self.show_results_screen
        ).pack(side="right", padx=10)

        tk.Label(
            self.root,
            text="اختر عرضاً واحداً أو أكثر للحصول على نتيجة أدق.",
            font=self.small_font, bg=self.bg, fg=self.muted
        ).pack()

    def show_results_screen(self):
        selected_symptoms = [
            symptom
            for symptom, var in self.checkbox_vars.items()
            if var.get()
        ]

        if not selected_symptoms:
            messagebox.showwarning(
                "تنبيه",
                "الرجاء تحديد عرض واحد على الأقل لتشخيصه برمجياً!"
            )
            return

        diagnoses_list = KNOWLEDGE_BASE[self.selected_category]["diagnoses"]

        selected_set = set(selected_symptoms)
        final_result = "لم يتم العثور على تشخيص مطابق للأعراض المحددة."
        final_recs = (
            "نوصي بفحص أجزاء الجهاز الفردية أو إعادة مراجعة "
            "الأعراض والخيارات المدخلة."
        )

        # أولاً: البحث عن تطابق كامل
        exact_matches = [
            item for item in diagnoses_list
            if set(item["symptoms"]) == selected_set
        ]

        if exact_matches:
            best_item = exact_matches[0]
            final_result = best_item["result"]
            final_recs = best_item["recommendations"]
        else:
            # ثانياً: اختيار التشخيص الذي يغطي أكبر عدد من الأعراض
            matching_items = [
                item for item in diagnoses_list
                if set(item["symptoms"]).issubset(selected_set)
            ]

            if matching_items:
                best_item = max(
                    matching_items,
                    key=lambda item: len(set(item["symptoms"]))
                )
                final_result = f"تشخيص تقريبي: {best_item['result']}"
                final_recs = best_item["recommendations"]

        self.clear_screen()

        lbl_title = tk.Label(
            self.root,
            text="تقرير تشخيص النظام الخبير المطور",
            font=self.title_font,
            bg="#f4f6f9",
            fg="#2c3e50",
            wraplength=580,
            justify="center"
        )
        lbl_title.pack(pady=15)

        lbl_res_title = tk.Label(
            self.root,
            text="[النتيجة المكتشفة بناءً على استدلال الأعراض]",
            font=("Tajawal", 12, "bold"),
            bg="#f4f6f9",
            fg="#c0392b"
        )
        lbl_res_title.pack(pady=5)

        lbl_result = tk.Label(
            self.root,
            text=final_result,
            font=("Tajawal", 13, "bold"),
            bg="#ebf5fb",
            fg="#2980b9",
            width=55,
            pady=8,
            relief="solid",
            bd=1,
            wraplength=500,
            justify="center"
        )
        lbl_result.pack(pady=10)

        lbl_rec_title = tk.Label(
            self.root,
            text="[خطوات الحل والتوصيات المقترحة للمشكلة]",
            font=("Tajawal", 12, "bold"),
            bg="#f4f6f9",
            fg="#27ae60"
        )
        lbl_rec_title.pack(pady=5)

        text_rec = tk.Text(
            self.root,
            font=self.text_font,
            width=55,
            height=8,
            bg="white",
            fg="#2c3e50",
            relief="solid",
            bd=1,
            padx=10,
            pady=10,
            wrap="word"
        )
        text_rec.insert(tk.END, final_recs)
        text_rec.config(state="disabled")
        text_rec.pack(pady=10)

        btn_restart = tk.Button(
            self.root,
            text="تشخيص مشكلة جديدة ↻",
            font=self.text_font,
            bg="#3498db",
            fg="white",
            bd=0,
            padx=20,
            pady=8,
            command=self.create_welcome_screen
        )
        btn_restart.pack(pady=20)


# --- 3. تشغيل البرنامج ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpertSystemApp(root)
    root.mainloop()