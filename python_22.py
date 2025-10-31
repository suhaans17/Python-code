import tkinter as tk
import random
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

cash = 1000
year = 0

alamont_price = 100
bergman_price = 300
halfwell_price = 500

alamont_shares = 0
bergman_shares = 0
halfwell_shares = 0

alamont_history = [alamont_price]
bergman_history = [bergman_price]
halfwell_history = [halfwell_price]

event_text = ""


def update_labels():
    info_text.set(
        "Year: " + str(year) + "\n" +
        "Cash: $" + str(cash) + "\n\n" +
        "Alamont: $" + str(alamont_price) + " (" + str(alamont_shares) + " shares)\n" +
        "Bergman: $" + str(bergman_price) + " (" + str(bergman_shares) + " shares)\n" +
        "Halfwell: $" + str(halfwell_price) + " (" + str(halfwell_shares) + " shares)\n\n" +
        "Event: " + event_text
    )


def buy(stock):
    global cash, alamont_shares, bergman_shares, halfwell_shares

    try:
        amount = int(entry.get())
    except:
        return

    if stock == "Alamont":
        if cash >= alamont_price * amount:
            cash -= alamont_price * amount
            alamont_shares += amount

    if stock == "Bergman":
        if cash >= bergman_price * amount:
            cash -= bergman_price * amount
            bergman_shares += amount

    if stock == "Halfwell":
        if cash >= halfwell_price * amount:
            cash -= halfwell_price * amount
            halfwell_shares += amount

    update_labels()


def sell(stock):
    global cash, alamont_shares, bergman_shares, halfwell_shares

    try:
        amount = int(entry.get())
    except:
        return

    if stock == "Alamont":
        if alamont_shares >= amount:
            alamont_shares -= amount
            cash += alamont_price * amount

    if stock == "Bergman":
        if bergman_shares >= amount:
            bergman_shares -= amount
            cash += bergman_price * amount

    if stock == "Halfwell":
        if halfwell_shares >= amount:
            halfwell_shares -= amount
            cash += halfwell_price * amount

    update_labels()


def random_event():
    global alamont_price, bergman_price, halfwell_price, event_text

    events = [
        ("Alamont faces a corruption scandal! Prices drop!", ["Alamont"], 0.6, None),
        ("Alamont secures major government contracts! Stock rises!", ["Alamont"], 1.4, None),

        ("Bergman discovers new oil reserves! Stock rises!", ["Bergman"], 1.5, None),
        ("Bergman hit by major oil spill fines! Prices tumble!", ["Bergman"], 0.65, None),

        ("Halfwell launches a new product! Investors cheer!", ["Halfwell"], 1.5, None),
        ("Halfwell’s product recall shocks the market! Stock falls!", ["Halfwell"], 0.7, None),

        ("Illegal gangs from Alamont and Halfwell get into a war over projects! {winner} keeps control!",
         ["Alamont", "Halfwell"], 1.3, 0.7),

        ("Tech partnership between Alamont and Halfwell boosts both!", 
         ["Alamont", "Halfwell"], 1.2, None),

        ("Bergman strikes trade deal that hurts Alamont’s exports!", 
         ["Bergman", "Alamont"], 1.3, 0.75),

        ("Global recession hits all companies!", 
         ["Alamont", "Bergman", "Halfwell"], 0.7, None),

        ("Market boom raises all ships! Every stock climbs!", 
         ["Alamont", "Bergman", "Halfwell"], 1.25, None),
    ]

    event = random.choice(events)

    # special case: head-to-head (winner/loser)
    if len(event[1]) == 2 and event[3] is not None:
        winner = random.choice(event[1])
        loser = event[1][0] if winner == event[1][1] else event[1][1]
        event_text = event[0].replace("{winner}", winner)

        if winner == "Alamont":
            alamont_price = int(alamont_price * event[2])
            halfwell_price = int(halfwell_price * event[3])
        elif winner == "Halfwell":
            halfwell_price = int(halfwell_price * event[2])
            alamont_price = int(alamont_price * event[3])

    else:
        event_text = event[0]
        for company in event[1]:
            if company == "Alamont":
                alamont_price = max(1, int(alamont_price * event[2]))
            if company == "Bergman":
                bergman_price = max(1, int(bergman_price * event[2]))
            if company == "Halfwell":
                halfwell_price = max(1, int(halfwell_price * event[2]))

    return event_text



def skip_year():
    global year, alamont_price, bergman_price, halfwell_price
    year += 1

    alamont_price = max(1, int(alamont_price * random.uniform(0.8, 1.3)))
    bergman_price = max(1, int(bergman_price * random.uniform(0.8, 1.3)))
    halfwell_price = max(1, int(halfwell_price * random.uniform(0.8, 1.3)))

    if random.random() < 0.4:  
        random_event()
    else:
        global event_text
        event_text = "No major events this year."

    alamont_history.append(alamont_price)
    bergman_history.append(bergman_price)
    halfwell_history.append(halfwell_price)

    update_labels()

    ax.clear()
    ax.plot(alamont_history, label="Alamont", color="blue")
    ax.plot(bergman_history, label="Bergman", color="green")
    ax.plot(halfwell_history, label="Halfwell", color="red")
    ax.set_title("Stock Prices Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Price ($)")
    ax.legend()
    canvas.draw()


root = tk.Tk()
root.title("Stock terminal")

info_text = tk.StringVar()
label = tk.Label(root, textvariable=info_text, font=("Arial", 12), justify="left")
label.pack(pady=10)

entry = tk.Entry(root)
entry.insert(0, "1")
entry.pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Button(frame, text="Buy Alamont", command=lambda: buy("Alamont")).grid(row=0, column=0, padx=5, pady=2)
tk.Button(frame, text="Sell Alamont", command=lambda: sell("Alamont")).grid(row=0, column=1, padx=5, pady=2)

tk.Button(frame, text="Buy Bergman", command=lambda: buy("Bergman")).grid(row=1, column=0, padx=5, pady=2)
tk.Button(frame, text="Sell Bergman", command=lambda: sell("Bergman")).grid(row=1, column=1, padx=5, pady=2)

tk.Button(frame, text="Buy Halfwell", command=lambda: buy("Halfwell")).grid(row=2, column=0, padx=5, pady=2)
tk.Button(frame, text="Sell Halfwell", command=lambda: sell("Halfwell")).grid(row=2, column=1, padx=5, pady=2)

tk.Button(root, text="Skip Year", command=skip_year, bg="orange").pack(pady=5)
tk.Button(root, text="Quit", command=root.destroy, bg="red").pack(pady=5)

fig, ax = plt.subplots(figsize=(5, 3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

update_labels()

root.mainloop()
