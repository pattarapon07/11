{% extends "base.html" %}

{% block content %}
<div class="container mt-5">
    <h2 style="color: blueviolet;">ยินดีต้อนรับเข้าสู่ประชากร</h2>
    
    <div class="mt-4">
        <table class="table table-hover table-bordered text-center">
            <thead class="table-light">
                <tr>
                    <th>รหัสประชากร</th>
                    <th>ชื่อประชากร</th>
                    <th>อายุ</th>
                    <th>วันที่เพิ่มข้อมูล</th>
                    <th>แก้ไข</th>
                    <th>ลบ</th>
                </tr>
            </thead>
            <tbody>
                {% for person in all_person %}
                <tr>
                    <td>{{ person.id }}</td>
                    <td>{{ person.name }}</td>
                    <td>{{ person.age }}</td>
                    <td>{{ person.date}}</td>
                    <td><a href="#" class="btn btn-warning btn-sm" style="background-color: #d81b60;">แก้ไข</a></td>
                    <td><a href="#" class="btn btn-danger btn-sm" style="background-color: #ff9800;">ลบ</a></td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}