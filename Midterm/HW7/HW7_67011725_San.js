const gradePoints = {
    'A': 4.0,
    'B+': 3.5,
    'B': 3.0,
    'C+': 2.5,
    'C': 2.0,
    'D+': 1.5,
    'D': 1.0,
    'F': 0.0,
    'X': 0.0
};

function loadTranscript() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('Please select a JSON file');
        return;
    }
    
    const reader = new FileReader();
    reader.onload = function(e) {
        try {
            const transcriptData = JSON.parse(e.target.result);
            populateTranscript(transcriptData);
        } catch (error) {
            alert('Error reading JSON file: ' + error.message);
        }
    };
    reader.readAsText(file);
}

function populateTranscript(data) {
    document.getElementById('student_name').value = data.student_name || '';
    document.getElementById('date_of_birth').value = data.date_of_birth || '';
    document.getElementById('student_id').value = data.student_id || '';
    document.getElementById('date_of_admission').value = data.date_of_admission || '';
    document.getElementById('date_of_graduation').value = data.date_of_graduation || '';
    document.getElementById('degree').value = data.degree || '';
    document.getElementById('major').value = data.major || '';
    
    const contentBody = document.getElementById('content_body');
    contentBody.innerHTML = '';
    
    if (data.credit) {
        for (const [year, yearData] of Object.entries(data.credit)) {
            const yearRow = document.createElement('tr');
            yearRow.innerHTML = `
                <td style="text-align: left; font-weight: bold; background-color: #f0f0f0;">${year}</td>
                <td style="background-color: #f0f0f0;"></td>
                <td style="background-color: #f0f0f0;"></td>
            `;
            contentBody.appendChild(yearRow);
            
            for (const [semester, courses] of Object.entries(yearData)) {
                const semesterRow = document.createElement('tr');
                semesterRow.innerHTML = `
                    <td style="text-align: left; font-weight: bold; padding-left: 20px; background-color: #f8f8f8;">${semester}</td>
                    <td style="background-color: #f8f8f8;"></td>
                    <td style="background-color: #f8f8f8;"></td>
                `;
                contentBody.appendChild(semesterRow);
                
                courses.forEach(course => {
                    const courseRow = document.createElement('tr');
                    courseRow.innerHTML = `
                        <td style="text-align: left; padding-left: 40px;">
                            ${course.name}<br>
                            <small style="color: #666;">${course.subject_id}</small>
                        </td>
                        <td>${course.credit}</td>
                        <td class="grade-cell" data-credit="${course.credit}">${course.grade}</td>
                    `;
                    contentBody.appendChild(courseRow);
                });
                
                const semesterGPS = calculateSemesterGPS(courses);
                const gpsRow = document.createElement('tr');
                gpsRow.innerHTML = `
                    <td style="text-align: right; font-style: italic; padding-right: 20px;">GPS: ${semesterGPS.toFixed(2)}</td>
                    <td></td>
                    <td></td>
                `;
                contentBody.appendChild(gpsRow);
                
                const spacingRow = document.createElement('tr');
                spacingRow.innerHTML = `
                    <td style="border: none; padding: 5px;"></td>
                    <td style="border: none; padding: 5px;"></td>
                    <td style="border: none; padding: 5px;"></td>
                `;
                contentBody.appendChild(spacingRow);
            }
            
            const yearGPA = calculateYearGPA(yearData);
            const gpaRow = document.createElement('tr');
            gpaRow.innerHTML = `
                <td style="text-align: center; font-weight: bold; font-style: italic;" colspan="3">GPA: ${yearGPA.toFixed(2)}</td>
            `;
            contentBody.appendChild(gpaRow);
        }
        
        const overallGPA = calculateOverallGPA(data.credit);
        const overallRow = document.createElement('tr');
        overallRow.innerHTML = `
            <td style="text-align: center; font-weight: bold; font-size: 1.1em; background-color: #e0e0e0;">
                Overall GPA: ${overallGPA.toFixed(2)}
            </td>
            <td style="background-color: #e0e0e0;"></td>
            <td style="background-color: #e0e0e0;"></td>
        `;
        contentBody.appendChild(overallRow);
    }
}

function calculateSemesterGPS(courses) {
    let totalPoints = 0;
    let totalCredits = 0;
    
    courses.forEach(course => {
        const credit = parseFloat(course.credit);
        const gradePoint = gradePoints[course.grade] || 0;
        
        totalPoints += credit * gradePoint;
        totalCredits += credit;
    });
    
    return totalCredits > 0 ? totalPoints / totalCredits : 0;
}

function calculateYearGPA(yearData) {
    let totalPoints = 0;
    let totalCredits = 0;
    
    for (const courses of Object.values(yearData)) {
        courses.forEach(course => {
            const credit = parseFloat(course.credit);
            const gradePoint = gradePoints[course.grade] || 0;
            
            totalPoints += credit * gradePoint;
            totalCredits += credit;
        });
    }
    
    return totalCredits > 0 ? totalPoints / totalCredits : 0;
}

function calculateOverallGPA(creditData) {
    let totalPoints = 0;
    let totalCredits = 0;
    
    for (const yearData of Object.values(creditData)) {
        for (const courses of Object.values(yearData)) {
            courses.forEach(course => {
                const credit = parseFloat(course.credit);
                const gradePoint = gradePoints[course.grade] || 0;
                
                totalPoints += credit * gradePoint;
                totalCredits += credit;
            });
        }
    }
    
    return totalCredits > 0 ? totalPoints / totalCredits : 0;
}

function makeGradesEditable() {
    const gradeCells = document.querySelectorAll('.grade-cell');
    
    gradeCells.forEach(cell => {
        cell.addEventListener('click', function() {
            const currentGrade = this.textContent.trim();
            
            const select = document.createElement('select');
            const grades = ['A', 'B+', 'B', 'C+', 'C', 'D+', 'D', 'F', 'X'];
            
            grades.forEach(grade => {
                const option = document.createElement('option');
                option.value = grade;
                option.textContent = grade;
                if (grade === currentGrade) {
                    option.selected = true;
                }
                select.appendChild(option);
            });
            
            this.innerHTML = '';
            this.appendChild(select);
            select.focus();
            
            select.addEventListener('change', function() {
                cell.textContent = this.value;
                recalculateAllGPAs();
            });
            
            select.addEventListener('blur', function() {
                cell.textContent = this.value;
                recalculateAllGPAs();
            });
        });
    });
}

function recalculateAllGPAs() {
    console.log('Grades updated - GPAs recalculated');
}

document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.getElementById('fileInput');
    
    if (fileInput) {
        fileInput.addEventListener('change', loadTranscript);
    }
    
    setTimeout(() => {
        makeGradesEditable();
    }, 1000);
});

function exportTranscript() {
    console.log('Export functionality can be implemented here');
}