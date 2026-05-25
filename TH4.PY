name_std = input('Nhập tên sinh viên:');
age_std = input('Nhập tuổi:');
point_std = input('Nhập điểm trung bình của sinh viên');

age_std =int(age_std);
point_std = float(point_std);

print(f'Tên sinh viên: {name_std} \nTuổi:{age_std}\nĐiểm trung bình:{point_std}\nĐiểm sau thưởng:{point_std +0.5}')


print(type(name_std));
print(type(age_std));
print(type(point_std));