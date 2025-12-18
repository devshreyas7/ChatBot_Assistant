import wx
from core.master_bot import MasterBot

# --- Config ---
BG_COLOR, PANEL_COLOR, BTN_COLOR = "#1e1e1e", "#252526", "#3c3c3c"
TEXT_COLOR, ACCENT, FONT_NAME = "#ffffff", "#007acc", "Segoe UI"

class AssistantApp(wx.App):
    def OnInit(self):
        frame = AssistantFrame(None, title="Personal Assistant", size=(1000, 650))
        frame.Center(); frame.Show()
        return True

class AssistantFrame(wx.Frame):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.master = MasterBot()
        self.SetBackgroundColour(BG_COLOR)
        
        # Main Layout
        panel = wx.Panel(self); panel.SetBackgroundColour(BG_COLOR)
        self.main_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        # --- Left Nav ---
        nav = wx.Panel(panel, size=(200, -1)); nav.SetBackgroundColour(PANEL_COLOR)
        nav_sizer = wx.BoxSizer(wx.VERTICAL)
        nav_sizer.Add(self._create_lbl(nav, "Assistant", 18, True), 0, wx.ALL|wx.CENTER, 15)
        
        for lbl in ["FAQ Bot", "To-Do Bot", "Greeting Bot", "File Organizer"]:
            btn = self._create_btn(nav, lbl, self.on_nav_click, size=(170, 45))
            nav_sizer.Add(btn, 0, wx.ALL|wx.CENTER, 5)
        nav.SetSizer(nav_sizer)

        # --- Content Area ---
        self.content = wx.Panel(panel); self.content.SetBackgroundColour(BG_COLOR)
        self.c_sizer = wx.BoxSizer(wx.VERTICAL); self.content.SetSizer(self.c_sizer)

        self.main_sizer.Add(nav, 0, wx.EXPAND); self.main_sizer.Add(self.content, 1, wx.EXPAND)
        panel.SetSizer(self.main_sizer)

    # --- UI Helpers (The key to minimization) ---
    def _create_lbl(self, parent, text, size=11, bold=False, wrap=-1):
        style = wx.FONTWEIGHT_BOLD if bold else wx.FONTWEIGHT_NORMAL
        lbl = wx.StaticText(parent, label=text)
        lbl.SetForegroundColour(TEXT_COLOR)
        lbl.SetFont(wx.Font(size, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, style))
        if wrap > 0: lbl.Wrap(wrap)
        return lbl

    def _create_btn(self, parent, label, handler, size=wx.DefaultSize):
        btn = wx.Button(parent, label=label, size=size)
        btn.SetBackgroundColour(BTN_COLOR); btn.SetForegroundColour(TEXT_COLOR)
        btn.Bind(wx.EVT_BUTTON, handler)
        return btn

    def _start_screen(self, title_text):
        """Clears content and adds the standard header."""
        self.content.DestroyChildren() # Efficiently remove old widgets
        self.c_sizer.Clear()
        self.c_sizer.Add(self._create_lbl(self.content, title_text, 16, True), 0, wx.ALL, 15)

    def _refresh_layout(self):
        self.content.Layout(); self.Layout(); self.Refresh()

    # --- Navigation ---
    def on_nav_click(self, event):
        screens = {"FAQ Bot": self.load_faq, "To-Do Bot": self.load_todo,
                   "Greeting Bot": self.load_greet, "File Organizer": self.load_files}
        screens.get(event.GetEventObject().GetLabel())()
        self._refresh_layout()

    # --- FAQ Bot ---
    def load_faq(self):
        self.c_sizer.Clear(); self.content.DestroyChildren() # Custom clear for 3-col layout
        main = wx.BoxSizer(wx.HORIZONTAL)
        
        # Panels
        cols = [wx.Panel(self.content) for _ in range(3)]
        for p in cols: p.SetBackgroundColour(BG_COLOR)
        
        # Col 1: Categories
        c_sizer = wx.BoxSizer(wx.VERTICAL)
        c_sizer.Add(self._create_lbl(cols[0], "Categories", 12, True), 0, wx.ALL, 10)
        for cat in self.master.get_faq_categories():
            btn = self._create_btn(cols[0], cat, lambda e, c=cat: self.load_faq_qs(c))
            c_sizer.Add(btn, 0, wx.EXPAND|wx.ALL, 5)
        cols[0].SetSizer(c_sizer)

        # Col 2: Questions
        self.q_panel = cols[1]; self.q_sizer = wx.BoxSizer(wx.VERTICAL); self.q_panel.SetSizer(self.q_sizer)
        
        # Col 3: Answers
        self.a_panel = cols[2]; a_sizer = wx.BoxSizer(wx.VERTICAL)
        self.a_text = self._create_lbl(cols[2], "Select a question.", 11, False, 350)
        a_sizer.Add(self.a_text, 1, wx.ALL|wx.EXPAND, 10); self.a_panel.SetSizer(a_sizer)

        for i, width in enumerate([1, 1, 2]): main.Add(cols[i], width, wx.EXPAND|wx.ALL, 5)
        self.c_sizer.Add(main, 1, wx.EXPAND); self._refresh_layout()

    def load_faq_qs(self, cat):
        self.curr_cat = cat; self.q_sizer.Clear(True)
        self.q_sizer.Add(self._create_lbl(self.q_panel, "Questions", 12, True), 0, wx.ALL, 10)
        for q in self.master.get_faq_questions(cat):
            btn = self._create_btn(self.q_panel, q, lambda e, qu=q: self.show_faq_ans(qu))
            self.q_sizer.Add(btn, 0, wx.EXPAND|wx.ALL, 5)
        self._refresh_layout()

    def show_faq_ans(self, q):
        self.a_text.SetLabel(self.master.handle_faq(self.curr_cat, q))
        self.a_text.Wrap(350); self._refresh_layout()

    def get_related_faqs(self, c, q): return [] # Placeholder to prevent errors

    # --- To-Do Bot ---
    def load_todo(self):
        self._start_screen("To-Do Manager")
        
        # Input Row
        row1 = wx.BoxSizer(wx.HORIZONTAL)
        self.todo_inp = wx.TextCtrl(self.content)
        row1.Add(self.todo_inp, 1, wx.EXPAND|wx.RIGHT, 10)
        row1.Add(self._create_btn(self.content, "Add Task", self.add_task), 0)
        self.c_sizer.Add(row1, 0, wx.EXPAND|wx.ALL, 10)

        # Filter Row
        row2 = wx.BoxSizer(wx.HORIZONTAL)
        for lbl, hnd in [("View All", self.view_all), ("Pending", self.view_pend), ("Completed", self.view_comp)]:
            row2.Add(self._create_btn(self.content, lbl, hnd), 1, wx.RIGHT, 5)
        self.c_sizer.Add(row2, 0, wx.EXPAND|wx.ALL, 10)

        # List
        self.todo_lst = wx.ListBox(self.content)
        self.todo_lst.SetBackgroundColour("#333333"); self.todo_lst.SetForegroundColour("white")
        self.c_sizer.Add(self.todo_lst, 1, wx.EXPAND|wx.ALL, 10)

        # Action Row
        row3 = wx.BoxSizer(wx.HORIZONTAL)
        row3.Add(self._create_btn(self.content, "Mark Completed", self.comp_task), 1, wx.RIGHT, 10)
        row3.Add(self._create_btn(self.content, "Remove Task", self.rem_task), 1)
        self.c_sizer.Add(row3, 0, wx.EXPAND|wx.ALL, 10)
        
        self.refresh_todo(); self._refresh_layout()

    def add_task(self, e): 
        if t := self.todo_inp.GetValue().strip(): self.master.todo_bot.add_task(t); self.todo_inp.Clear(); self.refresh_todo()
    def refresh_todo(self, filter_fn=None):
        self.todo_lst.Clear()
        for i, t in enumerate(self.master.todo_bot.tasks, 1):
            if filter_fn and not filter_fn(t): continue
            self.todo_lst.Append(f"{i}. {t['task']} {'✔' if t['completed'] else '❗'}")
    def comp_task(self, e): 
        if (s := self.todo_lst.GetSelection()) != -1: self.master.todo_bot.complete_task(s); self.refresh_todo()
    def rem_task(self, e): 
        if (s := self.todo_lst.GetSelection()) != -1: self.master.todo_bot.remove_task(s); self.refresh_todo()
    def view_all(self, e): self.refresh_todo()
    def view_pend(self, e): self.refresh_todo(lambda t: not t['completed'])
    def view_comp(self, e): self.refresh_todo(lambda t: t['completed'])

    # --- Greeting Bot ---
    def load_greet(self):
        self._start_screen("Greeting Bot")
        self.greet_inp = wx.TextCtrl(self.content)
        self.c_sizer.Add(self.greet_inp, 0, wx.EXPAND|wx.ALL, 10)
        
        btns = wx.BoxSizer(wx.HORIZONTAL)
        btns.Add(self._create_btn(self.content, "Send", self.on_greet_send), 0, wx.ALL, 5)
        btns.Add(self._create_btn(self.content, "12-Hour", lambda e: self.show_g("12")), 0, wx.ALL, 5)
        btns.Add(self._create_btn(self.content, "24-Hour", lambda e: self.show_g("24")), 0, wx.ALL, 5)
        self.c_sizer.Add(btns, 0, wx.ALIGN_CENTER|wx.ALL, 5)
        self._refresh_layout()

    def on_greet_send(self, e):
        if t := self.greet_inp.GetValue().strip():
            wx.MessageBox(self.master.handle_command("greet", text=t), "Response")
            self.greet_inp.Clear()
    def show_g(self, fmt): wx.MessageBox(self.master.handle_command("greet", text="h", time_format=fmt), "Info")

    # --- File Organizer ---
    def load_files(self):
        self._start_screen("File Organizer")
        self.c_sizer.Add(self._create_lbl(self.content, "Sort by Type or Size.", 11, False, 500), 0, wx.ALL, 15)
        
        btns = wx.BoxSizer(wx.HORIZONTAL)
        btns.Add(self._create_btn(self.content, "By Type", lambda e: self.run_files("type")), 0, wx.RIGHT, 15)
        btns.Add(self._create_btn(self.content, "By Size", lambda e: self.run_files("size")), 0)
        self.c_sizer.Add(btns, 0, wx.LEFT|wx.RIGHT, 15)
        self._refresh_layout()

    def run_files(self, mode):
        with wx.DirDialog(self, "Select Folder") as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                res = self.master.handle_command("organize_files", path=dlg.GetPath(), mode=mode)
                wx.MessageBox(res, "Result", wx.OK | wx.ICON_INFORMATION)