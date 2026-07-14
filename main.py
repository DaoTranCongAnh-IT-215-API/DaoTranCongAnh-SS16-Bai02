# Lỗi 1: Quan hệ 1-N (Department ↔ Employee)

# Vị trí lỗi: employees = relationship("Employee", back_populates="department_id")

# Tham chiếu nhầm giá trị

# Sửa: employees = relationship("Employee", back_populates="department")

# Lỗi 2: Quan hệ 1-1 (Employee ↔ Device)

# Vị trí gây lỗi: device = relationship("Device", back_populates="employee"), 
# employee_id = Column(Integer, ForeignKey("employees.id"))

# device chưa khai báo uselist= False
# employee_id chưa unique = True

# Sửa: device = relationship("Device",back_populates="employee",uselist=False), 
# employee_id = Column(Integer,ForeignKey("employees.id"),unique=True)

# Lỗi 3: Quan hệ N-N (Employee ↔ Project)

# Vị trí gây lỗi: projects = relationship("Project", back_populates="employees"), 
# employees = relationship("Employee", back_populates="projects")

# Chưa khai báo relationship()

# Sửa: projects = relationship("Project",secondary=employee_project,back_populates="employees"), 
# employees = relationship("Employee",secondary=employee_project,back_populates="projects")



from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base



employee_project = Table(
    "employee_project",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Quan hệ 1-N
    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    department = relationship(
        "Department",
        back_populates="employees"
    )

    device = relationship(
        "Device",
        back_populates="employee",
        uselist=False
    )

    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)

    # Quan hệ 1-1
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True
    )

    employee = relationship(
        "Employee",
        back_populates="device"
    )


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    # Quan hệ N-N
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )
