import pygame

_cache: dict = {}

def get_font(stack, size: int, bold: bool = False) -> pygame.font.Font:

    key = (tuple(stack), size, bold)
    if key in _cache:
        return _cache[key]

    path = None
    for name in stack:
        path = pygame.font.match_font(name, bold=bold)
        if path:
            break

    if path:
        font = pygame.font.Font(path, size)
    else:
        font = pygame.font.Font(None, int(size * 1.4))
        font.set_bold(bold)

    _cache[key] = font
    return font

def get_theme_font(settings, size: int) -> pygame.font.Font:

    key = ('theme', str(settings.font_file), size)
    if key in _cache:
        return _cache[key]
    try:
        font = pygame.font.Font(str(settings.font_file), size)
    except (pygame.error, FileNotFoundError, OSError) as e:
        print(f'Could not load custom font {settings.font_file}: {e}')
        font = get_font(settings.font_stack_display, size, bold=True)
    _cache[key] = font
    return font