document.addEventListener('DOMContentLoaded', function() {
    const labSelect = document.getElementById('lab-select');
    const testSelect = document.getElementById('test-select');
    const priceDisplay = document.getElementById('price-display');

    if (labSelect && testSelect) {
        labSelect.addEventListener('change', function() {
            const labId = this.value;
            
            // Clear current tests
            testSelect.innerHTML = '<option value="">Loading tests...</option>';

            if (labId) {
                // Fetch tests for selected lab via API
                fetch(`/api/get-tests/${labId}`)
                    .then(response => response.json())
                    .then(data => {
                        testSelect.innerHTML = '<option value="">-- Select a Test --</option>';
                        data.forEach(test => {
                            let option = document.createElement('option');
                            option.value = test.id;
                            option.text = `${test.name} ($${test.price})`;
                            option.dataset.price = test.price;
                            testSelect.add(option);
                        });
                    })
                    .catch(err => {
                        console.error('Error fetching tests:', err);
                        testSelect.innerHTML = '<option value="">Error loading tests</option>';
                    });
            } else {
                testSelect.innerHTML = '<option value="">Select a lab first</option>';
            }
        });

        // Update price display when test is selected
        testSelect.addEventListener('change', function() {
            const selectedOption = this.options[this.selectedIndex];
            const price = selectedOption.dataset.price;
            if (priceDisplay && price) {
                priceDisplay.innerHTML = `Total Cost: <strong>$${price}</strong>`;
            }
        });
    }
});