import tkinter as tk
from tkinter import ttk

class TarpPlanner:
    def __init__(self, root):
        self.root = root
        root.title("Rain Tarp Overlap Planner")
        root.geometry("900x650")
        root.minsize(760, 560)
        self.tiles = []
        ttk.Label(root, text="Rain Tarp Overlap Planner", font=("Segoe UI",18,"bold")).pack(pady=(12,2))
        ttk.Label(root, text="Select a triangular tarp piece, then click the layout to place it.").pack()
        bar = ttk.Frame(root, padding=10); bar.pack(fill="x")
        self.choice = tk.StringVar(value="A")
        for key, color in [("A","#38a3a5"),("B","#f4a261"),("C","#7b8cde")]:
            ttk.Radiobutton(bar, text=f"Piece {key}", value=key, variable=self.choice).pack(side="left", padx=8)
        ttk.Button(bar,text="Undo last",command=self.undo).pack(side="right",padx=4)
        ttk.Button(bar,text="Clear layout",command=self.clear).pack(side="right",padx=4)
        self.canvas = tk.Canvas(root,bg="#edf4ef",highlightthickness=1,highlightbackground="#cbd5ce")
        self.canvas.pack(fill="both",expand=True,padx=14,pady=8)
        self.canvas.bind("<Button-1>",self.place)
        self.status = ttk.Label(root,text="Covered cells: 0   •   Pieces placed: 0",font=("Segoe UI",11,"bold"))
        self.status.pack(pady=(0,12))
        self.colors={"A":"#38a3a5","B":"#f4a261","C":"#7b8cde"}
        self.draw()

    def place(self,event):
        # Snap placements to a simple 60 px layout grid.
        x=round(event.x/60)*60; y=round(event.y/60)*60
        key=self.choice.get()
        self.tiles.append((key,x,y))
        self.draw()

    def undo(self):
        if self.tiles: self.tiles.pop()
        self.draw()

    def clear(self):
        self.tiles.clear(); self.draw()

    def draw(self):
        c=self.canvas;c.delete("all")
        w=max(c.winfo_width(),500);h=max(c.winfo_height(),350)
        for x in range(0,w,30): c.create_line(x,0,x,h,fill="#dce7df")
        for y in range(0,h,30): c.create_line(0,y,w,y,fill="#dce7df")
        # Gear arrangement is a visual reference zone.
        c.create_rectangle(w*.39,h*.35,w*.62,h*.78,fill="#d6c6a8",outline="#8c795c",width=2)
        c.create_text(w*.505,h*.56,text="GEAR\nZONE",font=("Segoe UI",12,"bold"),fill="#66543d")
        c.create_oval(w*.12,h*.60,w*.28,h*.86,fill="#b9c8b7",outline="#637568",width=2)
        c.create_text(w*.20,h*.73,text="Pack",fill="#31443a",font=("Segoe UI",10,"bold"))
        c.create_rectangle(w*.72,h*.55,w*.88,h*.82,fill="#c4d5df",outline="#607d8b",width=2)
        c.create_text(w*.80,h*.68,text="Cook\nkit",fill="#35515e",font=("Segoe UI",10,"bold"))
        covered=set()
        for key,x,y in self.tiles:
            color=self.colors[key]
            coords=(x,y-42,x-40,y+30,x+40,y+30)
            c.create_polygon(*coords,fill=color,outline="#28545a",width=2,stipple="gray25")
            c.create_text(x,y+5,text=key,fill="#173b3d",font=("Segoe UI",10,"bold"))
            # Approximate coverage cells are counted on a 30px lattice.
            for gx in range(int(x-36),int(x+37),15):
                for gy in range(int(y-34),int(y+28),15):
                    if abs(gx-x)/40 + (gy-(y-30))/70 <= 1.05:
                        covered.add((round(gx/30),round(gy/30)))
        self.status.config(text=f"Covered area: {len(covered)} grid cells   •   Pieces placed: {len(self.tiles)}")

if __name__=="__main__":
    root=tk.Tk();TarpPlanner(root);root.mainloop()
