
# O.B. Montessori Center - Canteen Calculator
# ICT 10 - Error Handling
# Practical Activity by Rodolfo C. Lao III of 10-Ruby

from pyscript import document, when


# Calculate the total when the button is clicked
@when("click", "#calculate-btn")
def calculate_total(event):

    # Get the user's input
    price_input = document.getElementById("price").value
    quantity_input = document.getElementById("quantity").value

    try:
        # Convert the inputs into numbers
        price = float(price_input)
        quantity = int(quantity_input)

        # Check if the quantity is valid
        if quantity <= 0:
            document.getElementById("result").innerText = (
                "Quantity must be at least 1."
            )
            return

        # Calculate the subtotal
        total = price * quantity

        # Apply the appropriate discount
        if total >= 200:
            total = total * 0.90
            discount_message = "10% discount applied!"

        elif total >= 100:
            total = total * 0.95
            discount_message = "5% discount applied!"

        else:
            discount_message = "No discount applied."

        # Round the final total
        total = round(total, 2)

        # Display the final result
        document.getElementById("result").innerHTML = (
            f"<p class='discount-message'>{discount_message}</p>"
            f"<h2>₱{total:,.2f}</h2>"
            "<p class='result-label'>FINAL TOTAL</p>"
        )

    except ValueError:
        # Handle invalid numerical inputs
        document.getElementById("result").innerText = (
            "Please enter numbers only."
        )
