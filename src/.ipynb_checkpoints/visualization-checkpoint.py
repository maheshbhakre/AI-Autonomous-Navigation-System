import matplotlib.pyplot as plt
import time

def show_grid(grid, path, start, goal):
    plt.ion()  # interactive mode

    fig, ax = plt.subplots()
    ax.imshow(grid, cmap='gray')

    # Plot start & goal
    ax.scatter(start[1], start[0], color='green', label='Start')
    ax.scatter(goal[1], goal[0], color='red', label='Goal')

    agent, = ax.plot([], [], 'bo', label='Agent')  # moving agent

    for step in path:
        agent.set_data([step[1]], [step[0]])
        plt.draw()
        plt.pause(0.2)  # controls speed

    plt.ioff()
    plt.legend()
    plt.title("Autonomous Navigation (Live Movement)")
    plt.show()