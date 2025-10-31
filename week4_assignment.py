def calculate_sales_amount(meal_type, table_count, service_level):
    total_sales_amount = 0

    if meal_type == "breakfast":
        if service_level == "low":
            total_sales_amount = 30 * table_count
        elif service_level == "medium":
            total_sales_amount = 45 * table_count
        elif service_level == "high":
            total_sales_amount = 60 * table_count
        else:
            total_sales_amount = 0

    elif meal_type == "lunch":
        if service_level == "low":
            total_sales_amount = 40 * table_count
        elif service_level == "medium":
            total_sales_amount = 65 * table_count
        elif service_level == "high":
            total_sales_amount = 90 * table_count
        else:
            total_sales_amount = 0

    elif meal_type == "dinner":
        if service_level == "low":
            total_sales_amount = 55 * table_count
        elif service_level == "medium":
            total_sales_amount = 85 * table_count
        elif service_level == "high":
            total_sales_amount = 125 * table_count
        else:
            total_sales_amount = 0
    else:
        total_sales_amount = 0

    return total_sales_amount


def calculate_efficiency_score(shift_years, standard_tables, served_tables):
    expected_tables = 1000 + (shift_years * 100)
    table_capacity = expected_tables - standard_tables
    efficiency_percentage = (served_tables - standard_tables) / table_capacity * 100
    return efficiency_percentage


def determine_service_rating(efficiency_percent):
    if efficiency_percent < 50:
        return "Learning Stage"
    elif efficiency_percent < 60:
        return "Capable Stage"
    elif efficiency_percent < 70:
        return "Skilled Stage"
    elif efficiency_percent < 85:
        return "Accomplished Stage"
    elif efficiency_percent >= 85:
        return "Master Stage"
    else:
        return "Needs Improvement!"


def calculate_tip_earnings(sales, tables, rating_bonus):
    base_tips = sales * 0.05 + tables * 2

    if rating_bonus == "Learning Stage":
        bonus_earned = 0.5
    elif rating_bonus == "Capable Stage":
        bonus_earned = 1.0
    elif rating_bonus == "Skilled Stage":
        bonus_earned = 1.2
    elif rating_bonus == "Accomplished Stage":
        bonus_earned = 1.5
    elif rating_bonus == "Master Stage":
        bonus_earned = 1.8
    else:
        bonus_earned = 1.0

    final_tips = base_tips * bonus_earned
    return round(final_tips, 1)


def requires_mentoring(service_weeks, total_tables, avg_efficiency):
    if service_weeks >= 6 and avg_efficiency < 50:
        return True
    elif total_tables < 100 and avg_efficiency < 50:
        return True
    elif service_weeks >= 4 and avg_efficiency < 40:
        return True
    else:
        return False


def generate_service_summary(server, meal_type, tables, service_level, shift_years, standard_tables, served_tables, service_weeks):
    print("\n========================================")
    print("RESTAURANT SERVICE ANALYZER")
    print("========================================")

    total_sales_amount = calculate_sales_amount(meal_type, tables, service_level)
    efficiency_percentage = calculate_efficiency_score(shift_years, standard_tables, served_tables)
    rating = determine_service_rating(efficiency_percentage)
    tip_earnings = calculate_tip_earnings(total_sales_amount, tables, rating)

    if requires_mentoring(service_weeks, standard_tables, efficiency_percentage):
        mentoring_needed = "Yes"
    else:
        mentoring_needed = "No"

    print("Service Summary for:", server)
    print("----------------------------------------")
    print("Meal Type:", meal_type)
    print("Tables Served:", tables)
    print("Service Level:", service_level)
    print("Sales Amount: $", round(total_sales_amount, 2))
    print("Efficiency Percentage:", round(efficiency_percentage, 1), "%")
    print("Service Rating:", rating)
    print("Tip Earnings: $", tip_earnings)
    print("Service Weeks:", service_weeks)
    print("Mentoring Required:", mentoring_needed)
    print("========================================\n")



generate_service_summary("Quinn", "dinner", 45, "high", 3, 800, 1150, 3)
generate_service_summary("Reese", "lunch", 60, "medium", 5, 900, 1300, 5)
generate_service_summary("Skyler", "breakfast", 30, "low", 8, 850, 950, 7)

