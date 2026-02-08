# import heapq
# import time

# # ================= UNIFORM COST SEARCH (UCS) =================
# def uniform_cost_search_water(fields, costs, available_water):
#     step = 10
#     needs_units = tuple((need + step - 1) // step for need in fields)
#     available_units = available_water // step
#     start_state = (needs_units, available_units)
#     pq = [(0, start_state, [])]
#     visited = set()
#     nodes_expanded = 0

#     while pq:
#         cost, (needs, water_left), plan = heapq.heappop(pq)
#         if (needs, water_left) in visited:
#             continue
#         visited.add((needs, water_left))
#         nodes_expanded += 1

#         if all(n == 0 for n in needs):
#             total_liters = sum(a[1] for a in plan) * step
#             return {
#                 "cost": cost,
#                 "plan": [(f + 1, liters * step) for f, liters in plan],
#                 "total_liters": total_liters,
#                 "nodes_expanded": nodes_expanded
#             }

#         for f in range(len(needs)):
#             if needs[f] == 0:
#                 continue
#             for u in range(1, min(needs[f], water_left) + 1):
#                 new_needs = list(needs)
#                 new_needs[f] -= u
#                 new_water_left = water_left - u
#                 new_cost = cost + (u * step * costs[f])
#                 new_plan = plan + [(f, u)]
#                 heapq.heappush(pq, (new_cost, (tuple(new_needs), new_water_left), new_plan))

#     return {"cost": float("inf"), "plan": [], "total_liters": 0, "nodes_expanded": nodes_expanded}


# # ================= A* SEARCH =================
# def a_star_water_plan(field_needs, cost_per_liter, available_water):
#     step = 10
#     needs_units = tuple((n + step - 1) // step for n in field_needs)
#     available_units = available_water // step
#     n_fields = len(needs_units)

#     start_state = (needs_units, available_units)
#     pq = [(0, 0, start_state, [])]
#     best_cost = {start_state: 0}
#     nodes_expanded = 0

#     def is_goal(state):
#         rem, _ = state
#         return all(x == 0 for x in rem)

#     def heuristic(state):
#         rem, _ = state
#         est_cost = sum(rem[i] * step * cost_per_liter[i] for i in range(len(rem)))
#         return est_cost * 0.5

#     while pq:
#         f, g, state, path = heapq.heappop(pq)
#         rem, avail = state
#         nodes_expanded += 1

#         if is_goal(state):
#             readable_plan = [(f + 1, u * step) for (f, u) in path]
#             total_liters = sum(u * step for (_, u) in path)
#             return {
#                 "plan": readable_plan,
#                 "total_cost": g,
#                 "water_used": total_liters,
#                 "nodes_expanded": nodes_expanded
#             }

#         for f_idx in range(n_fields):
#             if rem[f_idx] == 0 or avail == 0:
#                 continue
#             max_units = min(rem[f_idx], avail)
#             for u in range(1, max_units + 1):
#                 new_rem = list(rem)
#                 new_rem[f_idx] -= u
#                 new_avail = avail - u
#                 new_state = (tuple(new_rem), new_avail)
#                 new_g = g + (u * step * cost_per_liter[f_idx])
#                 new_f = new_g + heuristic(new_state)
#                 if new_state not in best_cost or new_g < best_cost[new_state]:
#                     best_cost[new_state] = new_g
#                     new_path = path + [(f_idx, u)]
#                     heapq.heappush(pq, (new_f, new_g, new_state, new_path))

#     return {"plan": None, "total_cost": None, "water_used": None, "nodes_expanded": nodes_expanded}


# # =================== EXAMPLE USAGE ===================
# if __name__ == "__main__":
#     fields = [120, 80, 200]      # Water needs for each field
#     costs = [0.02, 0.03, 0.015]  # Cost per liter for each field
#     available_water = 300

#     print("=== Running UCS ===")
#     ucs_result = uniform_cost_search_water(fields, costs, available_water)
#     print(ucs_result)

#     print("\n=== Running A* ===")
#     astar_result = a_star_water_plan(fields, costs, available_water)
#     print(astar_result)

import heapq
import time
import customtkinter as ctk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ================= AI LOGIC =================

def uniform_cost_search_water(fields, costs, available_water):
    step = 10
    needs = tuple((n + step - 1) // step for n in fields)
    pq = [(0, (needs, available_water // step), [])]
    visited = set()
    nodes = 0

    while pq:
        cost, (rem, water), path = heapq.heappop(pq)
        if (rem, water) in visited:
            continue
        visited.add((rem, water))
        nodes += 1
        if all(x == 0 for x in rem):
            return {"cost": cost, "water": sum(u*step for _, u in path), "nodes": nodes,
                    "time": None, "plan": [(i+1,u*step) for i,u in path]}
        for i in range(len(rem)):
            if rem[i]==0 or water==0: continue
            for u in range(1, min(rem[i], water)+1):
                new = list(rem)
                new[i]-=u
                heapq.heappush(pq,(cost+u*step*costs[i],(tuple(new),water-u), path+[(i,u)]))
    return None

def a_star_water_plan(fields, costs, available):
    step = 10
    needs = tuple((n + step - 1)//step for n in fields)
    pq = [(0,0,(needs,available//step),[])]
    best = {}
    nodes = 0

    def h(rem): return sum(rem[i]*step*costs[i] for i in range(len(rem)))*0.5

    while pq:
        f,g,(rem,water),path = heapq.heappop(pq)
        nodes+=1
        if all(x==0 for x in rem):
            return {"cost":g,"water":sum(u*step for _,u in path),"nodes":nodes,
                    "time":None,"plan":[(i+1,u*step) for i,u in path]}
        for i in range(len(rem)):
            if rem[i]==0 or water==0: continue
            for u in range(1,min(rem[i],water)+1):
                new=list(rem)
                new[i]-=u
                ng=g+u*step*costs[i]
                state=(tuple(new),water-u)
                if state not in best or ng<best[state]:
                    best[state]=ng
                    heapq.heappush(pq,(ng+h(new),ng,state,path+[(i,u)]))
    return None

# ================= GUI =================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SmartWaterGUI(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Smart Water Agent Ultimate")
        self.geometry("1600x900")
        self.ucs_data = None
        self.astar_data = None
        self.fields = []
        self.costs = []

        # TITLE
        ctk.CTkLabel(self,text="Smart Water Usage Agent (UCS vs A*)", font=("Segoe UI",28,"bold")).pack(pady=15)

        # MAIN FRAME
        main = ctk.CTkFrame(self)
        main.pack(fill="both", expand=True, padx=15, pady=10)

        # LEFT PANEL (Input)
        left = ctk.CTkFrame(main,width=500)
        left.pack(side="left",fill="y", padx=10)

        ctk.CTkLabel(left,text="Configuration",font=("Segoe UI",20,"bold")).pack(pady=10)

        self.num_fields = ctk.IntVar(value=3)
        self.water = ctk.IntVar(value=300)

        ctk.CTkLabel(left,text="Number of Fields").pack()
        ctk.CTkEntry(left,textvariable=self.num_fields).pack(pady=5)

        ctk.CTkLabel(left,text="Available Water (L)").pack()
        ctk.CTkEntry(left,textvariable=self.water).pack(pady=5)

        ctk.CTkButton(left,text="Create Fields", command=self.create_fields).pack(pady=10)
        ctk.CTkButton(left,text="Run UCS",fg_color="#22c55e", command=self.run_ucs).pack(pady=5)
        ctk.CTkButton(left,text="Run A*",fg_color="#38bdf8", command=self.run_astar).pack(pady=5)
        ctk.CTkButton(left,text="Compare",fg_color="#facc15",text_color="black",command=self.compare).pack(pady=15)

        # FIELD SLIDERS
        self.fields_frame = ctk.CTkScrollableFrame(left,height=250)
        self.fields_frame.pack(pady=5,fill="x")

        # RIGHT PANEL (Output + Graph)
        right = ctk.CTkFrame(main)
        right.pack(side="right",fill="both",expand=True,padx=10)

        self.output = ctk.CTkTextbox(right,font=("Consolas",14))
        self.output.pack(fill="both",expand=True,pady=10)

        # GRAPH
        self.fig = Figure(figsize=(6,3))
        self.ax = self.fig.add_subplot(111)
        self.ax.set_title("Nodes & Time Comparison")
        self.canvas = FigureCanvasTkAgg(self.fig,right)
        self.canvas.get_tk_widget().pack(fill="both",expand=True)

    def create_fields(self):
        for w in self.fields_frame.winfo_children(): w.destroy()
        self.fields.clear()
        self.costs.clear()
        for i in range(self.num_fields.get()):
            f = ctk.IntVar(value=100)
            c = ctk.DoubleVar(value=0.02)
            self.fields.append(f)
            self.costs.append(c)
            ctk.CTkLabel(self.fields_frame,text=f"Field {i+1}").grid(row=i,column=0,padx=5,pady=2)
            ctk.CTkSlider(self.fields_frame,from_=0,to=500,variable=f,width=200).grid(row=i,column=1,padx=5)
            ctk.CTkSlider(self.fields_frame,from_=0,to=1,variable=c,width=200,number_of_steps=100).grid(row=i,column=2,padx=5)

    def run_ucs(self):
        start=time.time()
        self.ucs_data = uniform_cost_search_water([f.get() for f in self.fields],[c.get() for c in self.costs],self.water.get())
        self.ucs_data["time"]=time.time()-start
        self.show_result("UCS",self.ucs_data)

    def run_astar(self):
        start=time.time()
        self.astar_data = a_star_water_plan([f.get() for f in self.fields],[c.get() for c in self.costs],self.water.get())
        self.astar_data["time"]=time.time()-start
        self.show_result("A*",self.astar_data)

    def show_result(self,name,data):
        self.output.insert("end",f"\n=== {name} RESULT ===\n")
        for i,(fid,w) in enumerate(data["plan"],1):
            self.output.insert("end",f"{i}. Field {fid} → {w} L\n")
        self.output.insert("end",f"\nWater: {data['water']} L\nCost: {data['cost']:.3f}\nNodes: {data['nodes']}\nTime: {data['time']:.5f}s\n")

    def compare(self):
        if not self.ucs_data or not self.astar_data:
            messagebox.showwarning("Warning","Run both algorithms first!")
            return
        self.output.insert("end","\n=== COMPARISON ===\n")
        faster = "UCS" if self.ucs_data["time"]<self.astar_data["time"] else "A*"
        efficient = "UCS" if self.ucs_data["nodes"]<self.astar_data["nodes"] else "A*"
        self.output.insert("end",f"Faster Algorithm: {faster}\n")
        self.output.insert("end",f"More Efficient: {efficient}\n")

        # GRAPH
        self.ax.clear()
        self.ax.set_title("Nodes & Time Comparison")
        labels=["UCS","A*"]
        nodes=[self.ucs_data["nodes"],self.astar_data["nodes"]]
        times=[self.ucs_data["time"],self.astar_data["time"]]
        self.ax.bar(labels,nodes,label="Nodes",alpha=0.6)
        self.ax.bar(labels,times,label="Time",alpha=0.6)
        self.ax.legend()
        self.canvas.draw()

# ================= RUN =================

if __name__=="__main__":
    app=SmartWaterGUI()
    app.mainloop()
