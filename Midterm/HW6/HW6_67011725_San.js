let days_of_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
let currentMonth = 1;
let total_days_of_year = 0;
days_of_month.forEach(day => total_days_of_year += day);

const leftBtn = document.getElementById('leftBtn');
const rightBtn = document.getElementById('rightBtn');
const month = document.getElementById('month');
const tbody = document.getElementById('tbody');

leftBtn.addEventListener('click', (e) => {
    e.preventDefault();
    if(currentMonth <= 1){
        currentMonth = 12;
    } else {
        currentMonth--;
    }
    month.textContent = currentMonth;
    show_monthOf2025(currentMonth, total_days_of_year);
});

rightBtn.addEventListener('click', (e) => {
    e.preventDefault();
    if(currentMonth >= 12){
        currentMonth = 1;
    } else {
        currentMonth++;
    }
    month.textContent = currentMonth;
    show_monthOf2025(currentMonth, total_days_of_year);
});

const show_monthOf2025 = (m_of_year, total_days_of_year) => {
    let day = 1;
    const daysInMonth = days_of_month[m_of_year - 1];
    const firstDay = new Date(2025, m_of_year -1, 1);
    let startDay = firstDay.getDay();
    startDay = startDay === 0 ? 7 : startDay; // 0 = Sunday,... 6 = Saturday
    tbody.innerHTML = `
        <tr>
            <td>Mon</td>
            <td>Tue</td>
            <td>Wed</td>
            <td>Thu</td>
            <td>Fri</td>
            <td>Sat</td>
            <td>Sun</td>
        </tr>`;

    for(let week = 1;  day <= daysInMonth; week++){
        let tr = document.createElement('tr');
        for(let d = 1; d <= 7; d++){
            let td = document.createElement('td');
            if(week === 1 && d < startDay || day > daysInMonth){
                td.textContent = "";
            } else {
                td.textContent = day;
                if(d === 7) td.style.color = 'red';
                day++;
            }
            tr.appendChild(td);
        }
        tbody.appendChild(tr);
    }
};

show_monthOf2025(1, total_days_of_year);
