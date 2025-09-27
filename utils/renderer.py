# renderer.py

def render_plan_as_text(step_plan):
    preview = ["\n[bold magenta]🧠 Booster Plan Breakdown[/bold magenta]\n"]
    for i, step in enumerate(step_plan, start=1):
        action = step.get("action", "unknown")
        preview.append(f"[cyan]• Step {i}[/cyan]: [bold yellow]{action}[/bold yellow]")
        for key, value in step.items():
            if key != "action":
                shortened = str(value).replace("\n", "\\n")[:120]
                preview.append(f"    [dim]- {key}:[/] [white]{shortened}[/white]")
        preview.append("")  # Separator line
    return "\n".join(preview)