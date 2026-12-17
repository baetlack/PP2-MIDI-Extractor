import os
import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from extractor import extract

VERSION = '1.0.0'
TEXT = {
 'en': ['Extract recordings from Piano Partner 2 backups', 'Backup file', 'Output folder', 'Browse', 'Extract MIDI', 'Open folder', 'Ready', 'Processing…', 'Finished: {} MIDI file(s)', 'No MIDI found. Compressed or encrypted data is not supported.', 'Select a valid backup and output folder.', 'About'],
 'zh': ['从 Piano Partner 2 备份中提取录音', '备份文件', '输出目录', '浏览', '提取 MIDI', '打开目录', '就绪', '正在处理…', '完成：{} 个 MIDI 文件', '未找到 MIDI，不支持压缩或加密的内部数据。', '请选择有效备份和输出目录。', '关于']}

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('PP2 MIDI Extractor · v'+VERSION)
        self.geometry('760x520'); self.minsize(620,440)
        self.source=tk.StringVar(); self.output=tk.StringVar(); self.lang=tk.StringVar(value='简体中文'); self.status=tk.StringVar()
        self.events=queue.Queue(); self.busy=False
        p=ttk.Frame(self,padding=24); p.pack(fill='both',expand=True); p.columnconfigure(1,weight=1); p.rowconfigure(6,weight=1)
        ttk.Label(p,text='PP2 MIDI Extractor',font=('Segoe UI',23,'bold')).grid(row=0,column=0,columnspan=2,sticky='w')
        combo=ttk.Combobox(p,textvariable=self.lang,values=['简体中文','English'],state='readonly',width=12); combo.grid(row=0,column=2); combo.bind('<<ComboboxSelected>>',lambda _:self.translate())
        self.subtitle=ttk.Label(p); self.subtitle.grid(row=1,column=0,columnspan=3,sticky='w',pady=(4,24))
        self.labels=[]; self.buttons=[]; self.entries=[]
        for row,var,cmd in [(2,self.source,self.choose_source),(3,self.output,self.choose_output)]:
            label=ttk.Label(p); label.grid(row=row,column=0,sticky='w',padx=(0,12)); self.labels.append(label)
            entry=ttk.Entry(p,textvariable=var); entry.grid(row=row,column=1,sticky='ew',pady=7); self.entries.append(entry)
            b=ttk.Button(p,command=cmd); b.grid(row=row,column=2,padx=(10,0)); self.buttons.append(b)
        bar=ttk.Frame(p); bar.grid(row=4,column=0,columnspan=3,sticky='ew',pady=15)
        self.run=ttk.Button(bar,command=self.start); self.run.pack(side='left'); self.open=ttk.Button(bar,command=self.open_folder); self.open.pack(side='left',padx=8)
        self.about=ttk.Button(bar,command=lambda:messagebox.showinfo('PP2 MIDI Extractor',f'v{VERSION}\nMIT · Unofficial / 非官方\nOffline / 离线运行')); self.about.pack(side='right')
        self.progress=ttk.Progressbar(p,mode='indeterminate'); self.progress.grid(row=5,column=0,columnspan=3,sticky='ew',pady=(0,12))
        self.log=tk.Text(p,wrap='word',state='disabled',font=('Consolas',10)); self.log.grid(row=6,column=0,columnspan=3,sticky='nsew')
        ttk.Label(p,textvariable=self.status).grid(row=7,column=0,columnspan=3,sticky='w',pady=(12,0))
        self.translate(); self.after(100,self.poll)
    def t(self,i): return TEXT['zh' if self.lang.get()=='简体中文' else 'en'][i]
    def translate(self):
        self.subtitle.config(text=self.t(0))
        for i,l in enumerate(self.labels): l.config(text=self.t(i+1))
        for b in self.buttons: b.config(text=self.t(3))
        self.run.config(text=self.t(4)); self.open.config(text=self.t(5)); self.about.config(text=self.t(11)); self.status.set(self.t(7 if self.busy else 6))
    def choose_source(self):
        f=filedialog.askopenfilename(filetypes=[('PP2 backup','*.zip *.bak'),('All files','*.*')]);
        if f: self.source.set(f); self.output.set(str(Path(f).parent/'PP2_MIDI_Output'))
    def choose_output(self):
        f=filedialog.askdirectory();
        if f: self.output.set(f)
    def open_folder(self):
        try: os.startfile(self.output.get())
        except (OSError,AttributeError): messagebox.showerror('PP2 MIDI Extractor',self.t(10))
    def append(self,s):
        self.log.config(state='normal'); self.log.insert('end',s+'\n'); self.log.see('end'); self.log.config(state='disabled')
    def start(self):
        source,output=self.source.get(),self.output.get()
        if not Path(source).is_file() or not output.strip(): messagebox.showerror('PP2 MIDI Extractor',self.t(10)); return
        self.busy=True; self.status.set(self.t(7)); self.progress.start(12)
        for w in [self.run,*self.buttons,*self.entries]: w.config(state='disabled')
        def worker():
            try: self.events.put(('done',len(extract(source,output,lambda s:self.events.put(('log',s))))))
            except Exception as e: self.events.put(('error',str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def poll(self):
        try:
            while True:
                kind,value=self.events.get_nowait()
                if kind=='log': self.append(value); continue
                self.busy=False; self.progress.stop()
                for w in [self.run,*self.buttons,*self.entries]: w.config(state='normal')
                msg=self.t(8).format(value) if kind=='done' and value else self.t(9) if kind=='done' else value
                self.status.set(msg); self.append(msg)
                if kind=='error': messagebox.showerror('PP2 MIDI Extractor',msg)
        except queue.Empty: pass
        self.after(100,self.poll)

if __name__=='__main__': App().mainloop()
