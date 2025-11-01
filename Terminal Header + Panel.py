from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()
table = Table(title = "Top Languages")
table.add_column("Lang");
table.add_column("Score")
table.add_row("Python", "10/10");
table.add_row("Javascript", "9/10");
table.add_row("C#","8/10");
console.print(Panel("[bold cyan] 🌟 DASHBOARD 🌟 [/bold cyan]", border_style = "green"))
console.print(Panel(table, border_style = "yellow"))

input()
