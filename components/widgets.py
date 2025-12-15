"""
Interactive widget helpers for RISE presentations.

Provides convenient wrappers around ipywidgets with consistent styling
for use in Jupyter+RISE slideshows. All widgets integrate with the
rise-kit CSS theme system.

Usage:
    from components.widgets import load_rise_css, styled_button, card

    # At notebook start
    display(load_rise_css())

    # Create interactive elements
    button = styled_button("Click Me", style='primary')
    my_card = card("Title", "Content goes here", accent='indigo')
"""

import ipywidgets as widgets
from IPython.display import HTML


def load_rise_css():
    """
    Load rise-kit CSS theme and components.

    Call this at the start of your notebook to load the custom styling.
    Uses relative paths to assets/css/ directory.

    Returns:
        IPython.display.HTML: HTML object that loads CSS files

    Example:
        display(load_rise_css())
    """
    css_html = """
    <link rel="stylesheet" href="assets/css/theme.css">
    <link rel="stylesheet" href="assets/css/components.css">
    """
    return HTML(css_html)


def styled_button(label, style='primary', on_click=None):
    """
    Create a styled button widget.

    Args:
        label: Button text
        style: 'primary' or 'secondary'
        on_click: Optional callback function(button) on click

    Returns:
        ipywidgets.Button: Styled button widget
    """
    button = widgets.Button(description=label)
    button.add_class(f'btn-{style}')
    if on_click:
        button.on_click(on_click)
    return button


def text_input(placeholder='', description='', value=''):
    """
    Create a styled text input widget.

    Args:
        placeholder: Placeholder text
        description: Label text
        value: Initial value

    Returns:
        ipywidgets.Text: Styled text input widget
    """
    text = widgets.Text(
        value=value,
        placeholder=placeholder,
        description=description
    )
    text.add_class('input-styled')
    return text


def dropdown(options, description='', value=None):
    """
    Create a styled dropdown widget.

    Args:
        options: List of options to display
        description: Label text
        value: Initial selected value

    Returns:
        ipywidgets.Dropdown: Styled dropdown widget
    """
    dd = widgets.Dropdown(
        options=options,
        description=description,
        value=value
    )
    dd.add_class('dropdown-styled')
    return dd


def slider(min=0, max=100, value=50, step=1, description=''):
    """
    Create a styled slider widget.

    Automatically chooses IntSlider or FloatSlider based on step value.

    Args:
        min: Minimum value
        max: Maximum value
        value: Initial value
        step: Step size (1 for int, 0.1 for float)
        description: Label text

    Returns:
        ipywidgets.IntSlider or FloatSlider
    """
    if isinstance(step, int) and step == int(step):
        slider_widget = widgets.IntSlider(
            min=int(min), max=int(max), value=int(value),
            step=int(step), description=description
        )
    else:
        slider_widget = widgets.FloatSlider(
            min=float(min), max=float(max), value=float(value),
            step=float(step), description=description
        )
    slider_widget.add_class('slider-styled')
    return slider_widget


def output_box():
    """
    Create a styled output widget for capturing display content.

    Returns:
        ipywidgets.Output: Styled output widget

    Example:
        out = output_box()
        display(out)
        with out:
            print("This appears in the output box")
    """
    out = widgets.Output()
    out.add_class('output-styled')
    return out


def card(title, content, accent='indigo'):
    """
    Create a styled card component.

    Args:
        title: Card header text
        content: Card body content (can include HTML)
        accent: 'indigo', 'purple', or 'pink'

    Returns:
        ipywidgets.HTML: Card widget
    """
    html = f"""
    <div class="card accent-{accent}">
        <div class="card-header">{title}</div>
        <div class="card-body">{content}</div>
    </div>
    """
    return widgets.HTML(value=html)


def stat_card(value, label, glow='indigo'):
    """
    Create a stat card for displaying metrics.

    Args:
        value: Large stat value (e.g., "95%", "1.2M")
        label: Descriptive label
        glow: 'indigo', 'purple', or 'pink'

    Returns:
        ipywidgets.HTML: Stat card widget
    """
    html = f"""
    <div class="stat-card glow-{glow}">
        <div class="stat-value">{value}</div>
        <div class="stat-label">{label}</div>
    </div>
    """
    return widgets.HTML(value=html)


def callout(text, title='Note', style='info'):
    """
    Create a callout box for highlighting information.

    Args:
        text: Callout content
        title: Callout header
        style: 'info', 'warning', 'success', or 'error'

    Returns:
        ipywidgets.HTML: Callout widget
    """
    html = f"""
    <div class="callout {style}">
        <div class="callout-header">{title}</div>
        <div class="callout-body">{text}</div>
    </div>
    """
    return widgets.HTML(value=html)


def badge(text, style='primary'):
    """
    Create a badge HTML string for inline use.

    Args:
        text: Badge text
        style: 'primary', 'secondary', 'accent', or 'outline'

    Returns:
        str: HTML string for badge (not a widget)
    """
    return f'<span class="badge {style}">{text}</span>'


def progress_bar(percent):
    """
    Create a progress bar widget.

    Args:
        percent: Progress percentage (0-100)

    Returns:
        ipywidgets.HTML: Progress bar widget
    """
    percent = max(0, min(100, percent))
    html = f"""
    <div class="progress">
        <div class="progress-bar" style="width: {percent}%"></div>
    </div>
    """
    return widgets.HTML(value=html)
