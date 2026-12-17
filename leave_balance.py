
def calculate_leave_balance(total_leaves, leaves_taken):
    remaining_leaves = total_leaves - leaves_taken
    return remaining_leaves


def check_leave_availability(total_leaves, leaves_taken, requested_leaves):
    available_leaves = total_leaves - leaves_taken

    if requested_leaves <= available_leaves:
        return True
    else:
        return False
