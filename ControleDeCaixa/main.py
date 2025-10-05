import tkinter as tk
from tkinter import messagebox, Toplevel
from tkinter import ttk
import os

# --- Configurações de Cores ---
bg_color = 'white'
text_color = 'black'
accent_color = '#000080'  # Azul Marinho

# --- Caminhos dos Arquivos ---
users_file = 'users.txt'
products_file = 'products.txt'
customers_file = 'customers.txt'
images_dir = 'images'

# --- Funções de Banco de Dados ---
def create_files():
    if not os.path.exists(users_file):
        with open(users_file, 'w') as f:
            f.write('admin,1234\n')  # Usuário padrão
    if not os.path.exists(products_file):
        with open(products_file, 'w') as f:
            pass
    if not os.path.exists(customers_file):
        with open(customers_file, 'w') as f:
            pass
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)

def check_login(username, password):
    with open(users_file, 'r') as f:
        for line in f:
            user, pwd = line.strip().split(',')
            if user == username and pwd == password:
                return True
    return False

def add_user(username, password):
    # Verifica se o usuário já existe
    with open(users_file, 'r') as f:
        for line in f:
            user, _ = line.strip().split(',')
            if user == username:
                return False
    
    with open(users_file, 'a') as f:
        f.write(f"{username},{password}\n")
    return True

def save_product(name, value, quantity):
    products = get_products()
    found = False
    for prod in products:
        if prod['name'] == name:
            prod['quantity'] += quantity
            found = True
            break
    if not found:
        products.append({'name': name, 'value': float(value), 'quantity': int(quantity)})
    
    with open(products_file, 'w') as f:
        for prod in products:
            f.write(f"{prod['name']},{prod['value']},{prod['quantity']}\n")

def get_products():
    products = []
    if os.path.exists(products_file):
        with open(products_file, 'r') as f:
            for line in f:
                try:
                    name, value, quantity = line.strip().split(',')
                    products.append({'name': name, 'value': float(value), 'quantity': int(quantity)})
                except ValueError:
                    continue
    return products

def get_product_by_name(name):
    products = get_products()
    for prod in products:
        if prod['name'].lower() == name.lower():
            return prod
    return None

def update_product_quantity(name, change):
    products = get_products()
    for prod in products:
        if prod['name'].lower() == name.lower():
            prod['quantity'] += change
            break
    
    with open(products_file, 'w') as f:
        for prod in products:
            f.write(f"{prod['name']},{prod['value']},{prod['quantity']}\n")


def save_customer(name, contact):
    with open(customers_file, 'a') as f:
        f.write(f"{name},{contact}\n")

def get_customers():
    customers = []
    if os.path.exists(customers_file):
        with open(customers_file, 'r') as f:
            for line in f:
                try:
                    name, contact = line.strip().split(',')
                    customers.append({'name': name, 'contact': contact})
                except ValueError:
                    continue
    return customers

# --- Interface Gráfica (Cadastro de Usuário) ---
class RegisterApp:
    def __init__(self, master):
        self.master = master
        master.title("Cadastro de Usuário")
        master.geometry("300x200")
        master.configure(bg=bg_color)

        self.frame = tk.Frame(master, bg=bg_color)
        self.frame.pack(pady=20)
        
        tk.Label(self.frame, text="Novo Usuário:", bg=bg_color, fg=text_color).pack()
        self.entry_user = tk.Entry(self.frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_user.pack()

        tk.Label(self.frame, text="Nova Senha:", bg=bg_color, fg=text_color).pack()
        self.entry_pwd = tk.Entry(self.frame, show="*", bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_pwd.pack()

        tk.Label(self.frame, text="Repetir Senha:", bg=bg_color, fg=text_color).pack()
        self.entry_pwd_confirm = tk.Entry(self.frame, show="*", bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_pwd_confirm.pack()

        tk.Button(self.frame, text="Cadastrar", command=self.register_user, bg=accent_color, fg=bg_color, relief=tk.FLAT).pack(pady=10)

    def register_user(self):
        username = self.entry_user.get()
        password = self.entry_pwd.get()
        password_confirm = self.entry_pwd_confirm.get()
        
        if not username or not password or not password_confirm:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
            return

        if password != password_confirm:
            messagebox.showerror("Erro", "As senhas não coincidem.")
            return
        
        if add_user(username, password):
            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
            self.master.destroy()
        else:
            messagebox.showerror("Erro", "O usuário já existe. Escolha outro nome.")

# --- Interface Gráfica (Login) ---
class LoginApp:
    def __init__(self, master):
        self.master = master
        master.title("Login - Controle de Caixa")
        master.geometry("400x250")
        master.configure(bg=bg_color)

        self.frame = tk.Frame(master, bg=bg_color)
        self.frame.pack(pady=20)

        # Título
        self.label_title = tk.Label(self.frame, text="Controle de Caixa", font=("Helvetica", 16, "bold"), bg=bg_color, fg=accent_color)
        self.label_title.pack(pady=10)

        # Campo de Usuário
        self.label_user = tk.Label(self.frame, text="Usuário:", bg=bg_color, fg=text_color)
        self.label_user.pack()
        self.entry_user = tk.Entry(self.frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_user.pack()

        # Campo de Senha
        self.label_pwd = tk.Label(self.frame, text="Senha:", bg=bg_color, fg=text_color)
        self.label_pwd.pack()
        self.entry_pwd = tk.Entry(self.frame, show="*", bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_pwd.pack()

        # Botão de Login
        self.btn_login = tk.Button(self.frame, text="Entrar", command=self.login, bg=accent_color, fg=bg_color, relief=tk.FLAT)
        self.btn_login.pack(pady=5)
        
        # Botão de Cadastro
        self.btn_register = tk.Button(self.frame, text="Cadastrar-se", command=self.open_register_window, bg=accent_color, fg=bg_color, relief=tk.FLAT)
        self.btn_register.pack(pady=5)
        
    def login(self):
        username = self.entry_user.get()
        password = self.entry_pwd.get()

        if check_login(username, password):
            messagebox.showinfo("Login", "Login bem-sucedido!")
            self.master.destroy()
            root_main = tk.Tk()
            main_app = MainApp(root_main)
            root_main.mainloop()
        else:
            messagebox.showerror("Login", "Usuário ou senha incorretos.")

    def open_register_window(self):
        register_window = Toplevel(self.master)
        RegisterApp(register_window)

# --- Interface Gráfica (Principal) ---
class MainApp:
    def __init__(self, master):
        self.master = master
        master.title("Controle de Caixa")
        master.geometry("800x600")
        master.configure(bg=bg_color)

        self.notebook = ttk.Notebook(master)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

        # Abas
        self.products_frame = tk.Frame(self.notebook, bg=bg_color)
        self.customers_frame = tk.Frame(self.notebook, bg=bg_color)
        self.cashier_frame = tk.Frame(self.notebook, bg=bg_color)

        self.notebook.add(self.cashier_frame, text="Caixa")
        self.notebook.add(self.products_frame, text="Produtos")
        self.notebook.add(self.customers_frame, text="Clientes")
        
        self.setup_cashier_tab()
        self.setup_products_tab()
        self.setup_customers_tab()
        
    def setup_products_tab(self):
        tk.Label(self.products_frame, text="Controle de Produtos", font=("Helvetica", 14, "bold"), bg=bg_color, fg=accent_color).pack(pady=10)
        input_frame = tk.Frame(self.products_frame, bg=bg_color)
        input_frame.pack(pady=5)
        
        tk.Label(input_frame, text="Nome:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_prod_name = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_prod_name.pack(side=tk.LEFT, padx=5)

        tk.Label(input_frame, text="Valor:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_prod_value = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_prod_value.pack(side=tk.LEFT, padx=5)

        tk.Label(input_frame, text="Qtd:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_prod_qty = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_prod_qty.pack(side=tk.LEFT, padx=5)

        tk.Button(self.products_frame, text="Adicionar Produto", command=self.add_product, bg=accent_color, fg=bg_color, relief=tk.FLAT).pack(pady=10)
        
        self.product_list_frame = tk.Frame(self.products_frame, bg=bg_color)
        self.product_list_frame.pack(pady=10, fill='both', expand=True)

        self.update_product_list()
        
    def setup_customers_tab(self):
        tk.Label(self.customers_frame, text="Cadastro de Clientes", font=("Helvetica", 14, "bold"), bg=bg_color, fg=accent_color).pack(pady=10)
        input_frame = tk.Frame(self.customers_frame, bg=bg_color)
        input_frame.pack(pady=5)

        tk.Label(input_frame, text="Nome:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_cust_name = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_cust_name.pack(side=tk.LEFT, padx=5)

        tk.Label(input_frame, text="Contato:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_cust_contact = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_cust_contact.pack(side=tk.LEFT, padx=5)

        tk.Button(self.customers_frame, text="Adicionar Cliente", command=self.add_customer, bg=accent_color, fg=bg_color, relief=tk.FLAT).pack(pady=10)

        self.customer_list_frame = tk.Frame(self.customers_frame, bg=bg_color)
        self.customer_list_frame.pack(pady=10, fill='both', expand=True)
        
        self.update_customer_list()

    def setup_cashier_tab(self):
        self.current_sale = []
        self.total_value = 0.0

        # Frame de entrada e botões
        input_frame = tk.Frame(self.cashier_frame, bg=bg_color)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Produto:", bg=bg_color, fg=text_color).pack(side=tk.LEFT, padx=5)
        self.entry_cashier_prod = tk.Entry(input_frame, bg=bg_color, fg=text_color, insertbackground=text_color)
        self.entry_cashier_prod.pack(side=tk.LEFT, padx=5)
        self.entry_cashier_prod.bind('<Return>', lambda event: self.add_item_to_sale())

        tk.Button(input_frame, text="Adicionar", command=self.add_item_to_sale, bg=accent_color, fg=bg_color, relief=tk.FLAT).pack(side=tk.LEFT, padx=5)

        # Frame da lista de itens
        self.sale_list_frame = tk.Frame(self.cashier_frame, bg=bg_color)
        self.sale_list_frame.pack(fill='both', expand=True, padx=10, pady=5)

        # Label para exibir o total
        self.total_label = tk.Label(self.cashier_frame, text="TOTAL: R$ 0.00", font=("Helvetica", 16, "bold"), bg=bg_color, fg=accent_color)
        self.total_label.pack(pady=10)

        # Botões de controle da venda
        buttons_frame = tk.Frame(self.cashier_frame, bg=bg_color)
        buttons_frame.pack(pady=10)
        
        tk.Button(buttons_frame, text="Finalizar Venda", command=self.finalize_sale, bg=accent_color, fg=bg_color, relief=tk.FLAT).pack(side=tk.LEFT, padx=10)
        tk.Button(buttons_frame, text="Cancelar Venda", command=self.cancel_sale, bg='#dc3545', fg=bg_color, relief=tk.FLAT).pack(side=tk.LEFT, padx=10)


    def add_item_to_sale(self):
        product_name = self.entry_cashier_prod.get().strip()
        if not product_name:
            return

        product = get_product_by_name(product_name)
        if product is None:
            messagebox.showerror("Erro", "Produto não encontrado.")
            return

        if product['quantity'] < 1:
            messagebox.showwarning("Aviso", "Produto sem estoque!")
            return
            
        self.current_sale.append(product)
        self.total_value += product['value']
        
        self.update_sale_list()
        self.entry_cashier_prod.delete(0, tk.END)

    def update_sale_list(self):
        for widget in self.sale_list_frame.winfo_children():
            widget.destroy()

        if not self.current_sale:
            tk.Label(self.sale_list_frame, text="Nenhum item na venda.", bg=bg_color, fg=text_color).pack()
            self.total_value = 0.0
        else:
            tk.Label(self.sale_list_frame, text="Itens da Venda:", font=("Helvetica", 10, "bold"), bg=bg_color, fg=text_color).pack(pady=5)
            for item in self.current_sale:
                tk.Label(self.sale_list_frame, text=f"-> {item['name']} - R${item['value']:.2f}", bg=bg_color, fg=text_color, borderwidth=1, relief="solid").pack(fill='x', padx=10, pady=2)
        
        self.total_label.config(text=f"TOTAL: R$ {self.total_value:.2f}")

    def finalize_sale(self):
        if not self.current_sale:
            messagebox.showwarning("Aviso", "Não há itens para finalizar a venda.")
            return

        # Diminui a quantidade de cada produto vendido do estoque
        for item in self.current_sale:
            update_product_quantity(item['name'], -1)
        
        messagebox.showinfo("Venda Finalizada", f"Venda de R$ {self.total_value:.2f} finalizada com sucesso!")
        self.cancel_sale() # Limpa a venda atual

    def cancel_sale(self):
        self.current_sale = []
        self.total_value = 0.0
        self.update_sale_list()
        self.update_product_list() # Atualiza a lista de produtos após a venda

    def add_product(self):
        name = self.entry_prod_name.get()
        value = self.entry_prod_value.get()
        quantity = self.entry_prod_qty.get()
        
        try:
            value = float(value)
            quantity = int(quantity)
            if name and value >= 0 and quantity >= 0:
                save_product(name, value, quantity)
                messagebox.showinfo("Sucesso", f"Produto '{name}' adicionado/atualizado!")
                self.entry_prod_name.delete(0, tk.END)
                self.entry_prod_value.delete(0, tk.END)
                self.entry_prod_qty.delete(0, tk.END)
                self.update_product_list()
            else:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos corretamente.")
        except ValueError:
            messagebox.showerror("Erro", "Valor e quantidade devem ser números.")

    def update_product_list(self):
        for widget in self.product_list_frame.winfo_children():
            widget.destroy()

        products = get_products()
        if not products:
            tk.Label(self.product_list_frame, text="Nenhum produto cadastrado.", bg=bg_color, fg=text_color).pack()
            return

        tk.Label(self.product_list_frame, text="Lista de Produtos:", font=("Helvetica", 10, "bold"), bg=bg_color, fg=text_color).pack()
        for prod in products:
            tk.Label(self.product_list_frame, text=f"Nome: {prod['name']} | Valor: R${prod['value']:.2f} | Estoque: {prod['quantity']}", bg=bg_color, fg=text_color, borderwidth=1, relief="solid").pack(fill='x', padx=10, pady=2)

    def add_customer(self):
        name = self.entry_cust_name.get()
        contact = self.entry_cust_contact.get()

        if name and contact:
            save_customer(name, contact)
            messagebox.showinfo("Sucesso", f"Cliente '{name}' adicionado!")
            self.entry_cust_name.delete(0, tk.END)
            self.entry_cust_contact.delete(0, tk.END)
            self.update_customer_list()
        else:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")

    def update_customer_list(self):
        for widget in self.customer_list_frame.winfo_children():
            widget.destroy()

        customers = get_customers()
        if not customers:
            tk.Label(self.customer_list_frame, text="Nenhum cliente cadastrado.", bg=bg_color, fg=text_color).pack()
            return
        
        tk.Label(self.customer_list_frame, text="Lista de Clientes:", font=("Helvetica", 10, "bold"), bg=bg_color, fg=text_color).pack()
        for cust in customers:
            tk.Label(self.customer_list_frame, text=f"Nome: {cust['name']} | Contato: {cust['contact']}", bg=bg_color, fg=text_color, borderwidth=1, relief="solid").pack(fill='x', padx=10, pady=2)
            
if __name__ == "__main__":
    create_files()
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()
