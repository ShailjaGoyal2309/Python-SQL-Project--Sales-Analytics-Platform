if (document.getElementById("regionChart")) {
    new Chart(document.getElementById("regionChart"), {
        type: "bar",
        data: {
            labels: regionLabels,
            datasets: [{
                label: "Region Sales",
                data: regionSales
            }]
        }
    });
}

if (document.getElementById("cityChart")) {
    new Chart(document.getElementById("cityChart"), {
        type: "bar",
        data: {
            labels: cityLabels,
            datasets: [{
                label: "City Sales",
                data: citySales
            }]
        }
    });
}

if (document.getElementById("categoryChart")) {
    new Chart(document.getElementById("categoryChart"), {
        type: "pie",
        data: {
            labels: categoryLabels,
            datasets: [{
                data: categorySales
            }]
        }
    });
}

if (document.getElementById("monthlyChart")) {
    new Chart(document.getElementById("monthlyChart"), {
        type: "line",
        data: {
            labels: monthLabels,
            datasets: [{
                label: "Monthly Sales",
                data: monthSales
            }]
        }
    });
}

if (document.getElementById("productChart")) {
    new Chart(document.getElementById("productChart"), {
        type: "bar",
        data: {
            labels: productLabels,
            datasets: [{
                label: "Product Sales",
                data: productSales
            }]
        }
    });
}

/* COUNTRY SALES */

if (document.getElementById("countryChart")) {

    new Chart(
        document.getElementById("countryChart"),
        {
            type: "bar",
            data: {
                labels: countryLabels,
                datasets: [{
                    label: "Country Sales",
                    data: countrySales
                }]
            }
        }
    );
}


/* CUSTOMER SALES */

if (document.getElementById("customerChart")) {

    new Chart(
        document.getElementById("customerChart"),
        {
            type: "bar",
            data: {
                labels: customerLabels,
                datasets: [{
                    label: "Customer Sales",
                    data: customerSales
                }]
            }
        }
    );
}


/* QUANTITY BY PRODUCT */

if (document.getElementById("quantityChart")) {

    new Chart(
        document.getElementById("quantityChart"),
        {
            type: "doughnut",
            data: {
                labels: quantityLabels,
                datasets: [{
                    data: quantityValues
                }]
            }
        }
    );
}