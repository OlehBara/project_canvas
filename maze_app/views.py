# maze_app/views.py
from django.shortcuts import render

def maze_view(request):
    maze = [
        [0, 1, 1, 1, 1],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 1],
        [1, 0, 1, 0, 1],
        [1, 0, 1, 0, 0]
    ]
    return render(request, 'maze_app/maze.html', {'maze': maze})