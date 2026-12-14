
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

def show_robot_animation(action="ready"):

    fig, ax = plt.subplots(figsize=(4, 5))

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.set_title("BEGINNER AI ROBOT TEAM")

    # Head
    ax.add_patch(Circle((0, 2.3), 0.7, color="lightblue"))

    # Eyes
    ax.add_patch(Circle((-0.25, 2.4), 0.08, color="black"))
    ax.add_patch(Circle((0.25, 2.4), 0.08, color="black"))

    # Body
    ax.add_patch(Rectangle(
        (-0.6, 0.3), 1.2, 1.3, color="steelblue"
    ))

    left_y = 0.5
    right_y = 0.5

    if action == "left_hand":
        left_y = 2.5
    elif action == "right_hand":
        right_y = 2.5
    elif action == "both_hands":
        left_y = 2.5
        right_y = 2.5
    elif action == "greet":
        right_y = 2.5
    elif action == "dance":
        left_y = 1.8
        right_y = 1.8

    ax.plot([-0.6, -1.5], [1.3, left_y],
            linewidth=10, color="gray")

    ax.plot([0.6, 1.5], [1.3, right_y],
            linewidth=10, color="gray")

    ax.plot([-0.3, -0.5], [0.3, -1],
            linewidth=10, color="gray")

    ax.plot([0.3, 0.5], [0.3, -1],
            linewidth=10, color="gray")

    st.pyplot(fig)
    plt.close(fig)
