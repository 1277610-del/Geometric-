import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence
    """
    sequence = []
    for n in range(num_terms):
        term = first_term + n * common_difference
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The geometric sequence
    """
    sequence = []
    for n in range(num_terms):
        term = first_term * (common_ratio ** n)
        sequence.append(term)
    return sequence

def calculate_geometric_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric sequence.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms
    
    Returns:
        float: The sum of the geometric sequence
    """
    if common_ratio == 1:
        return num_terms * first_term
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def format_sequence_display(sequence):
    """
    Format the sequence for display, handling both integers and floats appropriately.
    
    Args:
        sequence (list): The arithmetic sequence
    
    Returns:
        str: Formatted string representation of the sequence
    """
    formatted_terms = []
    for term in sequence:
        if term == int(term):
            formatted_terms.append(str(int(term)))
        else:
            formatted_terms.append(f"{term:.2f}")
    
    return ", ".join(formatted_terms)

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Sequence Generator")
    st.markdown("Generate arithmetic and geometric sequences with custom parameters")
    
    # Sequence type selector
    st.header("Sequence Type")
    sequence_type = st.radio(
        "Choose sequence type:",
        ["Arithmetic Sequence", "Geometric Sequence"],
        help="Select whether to generate an arithmetic or geometric sequence"
    )
    
    # Create input section
    st.header("Input Parameters")
    
    # Create three columns for better layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            help="The first term of the sequence"
        )
    
    with col2:
        if sequence_type == "Arithmetic Sequence":
            second_param = st.number_input(
                "Common Difference (d)",
                value=1.0,
                help="The constant difference between consecutive terms"
            )
        else:  # Geometric Sequence
            second_param = st.number_input(
                "Common Ratio (r)",
                value=2.0,
                help="The constant ratio between consecutive terms"
            )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (1-1000)"
        )
    
    # Input validation
    if num_terms <= 0:
        st.error("❌ Number of terms must be a positive integer!")
        return
    
    if num_terms > 1000:
        st.error("❌ Number of terms cannot exceed 1000!")
        return
    
    # Generate button
    if st.button("Generate Sequence", type="primary"):
        try:
            # Generate the sequence based on type
            if sequence_type == "Arithmetic Sequence":
                sequence = generate_arithmetic_sequence(first_term, second_param, int(num_terms))
                sequence_sum = sum(sequence)
            else:  # Geometric Sequence
                sequence = generate_geometric_sequence(first_term, second_param, int(num_terms))
                sequence_sum = calculate_geometric_sum(first_term, second_param, int(num_terms))
            
            # Display results section
            st.header("Results")
            
            # Show the mathematical formula
            st.subheader("📐 Formula")
            if sequence_type == "Arithmetic Sequence":
                st.latex(r"a_n = a_1 + (n-1) \times d")
                st.markdown(f"**With your values:** aₙ = {first_term} + (n-1) × {second_param}")
            else:  # Geometric Sequence
                st.latex(r"a_n = a_1 \times r^{(n-1)}")
                st.markdown(f"**With your values:** aₙ = {first_term} × {second_param}^(n-1)")
            
            # Display sequence information
            st.subheader("📊 Sequence Information")
            
            info_col1, info_col2, info_col3 = st.columns(3)
            with info_col1:
                st.metric("First Term", first_term)
            with info_col2:
                if sequence_type == "Arithmetic Sequence":
                    st.metric("Common Difference", second_param)
                else:
                    st.metric("Common Ratio", second_param)
            with info_col3:
                st.metric("Number of Terms", int(num_terms))
            
            # Display the sequence
            st.subheader("🔢 Generated Sequence")
            
            # Format and display the sequence
            formatted_sequence = format_sequence_display(sequence)
            st.code(formatted_sequence, language=None)
            
            # Display as a list for better readability
            st.subheader("📝 Detailed Terms")
            
            # Create a table showing term number and value using native Streamlit
            table_data = []
            for i, term in enumerate(sequence, 1):
                if term == int(term):
                    term_display = int(term)
                else:
                    term_display = round(term, 2)
                table_data.append({"Term Position (n)": i, "Term Value (aₙ)": term_display})
            
            st.table(table_data)
            
            # Show sum if requested
            with st.expander("📈 Additional Information"):
                if sequence_sum == int(sequence_sum):
                    display_sum = int(sequence_sum)
                else:
                    display_sum = round(sequence_sum, 2)
                
                st.metric("Sum of all terms", display_sum)
                
                # Show the sum formula based on sequence type
                if sequence_type == "Arithmetic Sequence":
                    st.markdown("**Sum Formula for Arithmetic Sequence:**")
                    st.latex(r"S_n = \frac{n}{2}(2a_1 + (n-1)d)")
                    st.markdown(f"**Calculation:** S_{int(num_terms)} = {int(num_terms)}/2 × (2×{first_term} + ({int(num_terms)}-1)×{second_param}) = {display_sum}")
                else:  # Geometric Sequence
                    st.markdown("**Sum Formula for Geometric Sequence:**")
                    if second_param == 1:
                        st.latex(r"S_n = n \times a_1 \text{ (when r = 1)}")
                        st.markdown(f"**Calculation:** S_{int(num_terms)} = {int(num_terms)} × {first_term} = {display_sum}")
                    else:
                        st.latex(r"S_n = a_1 \times \frac{1 - r^n}{1 - r} \text{ (when r ≠ 1)}")
                        st.markdown(f"**Calculation:** S_{int(num_terms)} = {first_term} × (1 - {second_param}^{int(num_terms)}) / (1 - {second_param}) = {display_sum}")
                
                # Show range
                min_term = min(sequence)
                max_term = max(sequence)
                if min_term == int(min_term):
                    min_term = int(min_term)
                if max_term == int(max_term):
                    max_term = int(max_term)
                
                range_col1, range_col2 = st.columns(2)
                with range_col1:
                    st.metric("Minimum Term", min_term)
                with range_col2:
                    st.metric("Maximum Term", max_term)
            
        except Exception as e:
            st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
    
    # Add some educational content
    with st.expander("ℹ️ About Sequences"):
        if sequence_type == "Arithmetic Sequence":
            st.markdown("""
            An **arithmetic sequence** is a sequence of numbers where the difference between consecutive terms is constant.
            
            **Key Components:**
            - **First Term (a₁):** The starting value of the sequence
            - **Common Difference (d):** The constant value added to each term to get the next term
            - **nth Term Formula:** aₙ = a₁ + (n-1) × d
            - **Sum Formula:** Sₙ = n/2 × (2a₁ + (n-1)d)
            
            **Examples:**
            - 2, 4, 6, 8, 10... (first term = 2, common difference = 2)
            - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
            - 5, 5, 5, 5, 5... (first term = 5, common difference = 0)
            """)
        else:  # Geometric Sequence
            st.markdown("""
            A **geometric sequence** is a sequence of numbers where each term after the first is found by multiplying the previous term by a constant called the common ratio.
            
            **Key Components:**
            - **First Term (a₁):** The starting value of the sequence
            - **Common Ratio (r):** The constant value by which each term is multiplied to get the next term
            - **nth Term Formula:** aₙ = a₁ × r^(n-1)
            - **Sum Formula:** 
              - When r ≠ 1: Sₙ = a₁ × (1 - r^n) / (1 - r)
              - When r = 1: Sₙ = n × a₁
            
            **Examples:**
            - 2, 6, 18, 54, 162... (first term = 2, common ratio = 3)
            - 100, 50, 25, 12.5, 6.25... (first term = 100, common ratio = 0.5)
            - 1, -2, 4, -8, 16... (first term = 1, common ratio = -2)
            - 5, 5, 5, 5, 5... (first term = 5, common ratio = 1)
            """)

if __name__ == "__main__":
    main()
