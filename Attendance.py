import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import datetime
from collections import defaultdict

class AttendanceSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize data
        self.total_classes = 40
        self.minimum_attendance = 75
        self.class_dates = []
        self.attendance_records = defaultdict(list)
        
        # Initialize sample students
        self.initialize_students()
        
        # Setup GUI
        self.setup_ui()
        
    def initialize_students(self):
        """Initialize sample student data"""
        self.students = {
            'S001': {'name': 'Ahmed', 'present': 0, 'absent': 0},
            'S002': {'name': 'Wahaj', 'present': 0, 'absent': 0},
            'S003': {'name': 'Shaheer', 'present': 0, 'absent': 0},
            'S004': {'name': 'Huzaifa', 'present': 0, 'absent': 0},
            'S005': {'name': 'Hisham', 'present': 0, 'absent': 0},
            'S006': {'name': 'Haroon', 'present': 0, 'absent': 0},
            'S007': {'name': 'Talha', 'present': 0, 'absent': 0},
            'S008': {'name': 'Hockey', 'present': 0, 'absent': 0},
            'S009': {'name': 'Nahyan', 'present': 0, 'absent': 0},
            'S010': {'name': 'Mubashir Suriya', 'present': 0, 'absent': 0}
        }
        
    def setup_ui(self):
        """Setup the main UI"""
        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="📊 ATTENDANCE MANAGEMENT SYSTEM", 
                              font=('Arial', 20, 'bold'), 
                              bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel for buttons
        left_panel = tk.Frame(main_container, bg='#ecf0f1', width=200)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Buttons
        button_style = {'font': ('Arial', 11), 'bg': '#3498db', 'fg': 'white',
                       'width': 18, 'pady': 10, 'bd': 0, 'relief': tk.RAISED}
        
        tk.Button(left_panel, text="👥 List All Students", 
                 command=self.show_students, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="✓ Mark Attendance", 
                 command=self.mark_attendance, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="⚠ Show Absentees", 
                 command=self.show_absentees, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="📊 Statistics", 
                 command=self.show_statistics, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="🥇 Ranking", 
                 command=self.show_ranking, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="📋 Full Report", 
                 command=self.show_full_report, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="💾 Save Report", 
                 command=self.save_report, **button_style).pack(pady=5, padx=10)
        
        tk.Button(left_panel, text="❌ Exit", 
                 command=self.root.quit, **button_style).pack(pady=20, padx=10)
        
        # Status bar
        status_frame = tk.Frame(left_panel, bg='#34495e', height=30)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X)
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(status_frame, text="Ready", 
                                     bg='#34495e', fg='white', font=('Arial', 9))
        self.status_label.pack(pady=5)
        
        # Right panel for display
        self.right_panel = tk.Frame(main_container, bg='white')
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Welcome message
        self.show_welcome()
        
    def show_welcome(self):
        """Display welcome message"""
        self.clear_right_panel()
        
        welcome_text = """
        🎯 ATTENDANCE MANAGEMENT SYSTEM
        
        Total Classes: 40
        Minimum Required Attendance: 75%
        
        Features:
        • List all students
        • Mark attendance with real-time date
        • Show absentees with percentages
        • Display detailed statistics
        • Show attendance ranking
        • Generate comprehensive reports
        • Save reports to file
        
        Click any button to get started!
        """
        
        welcome_label = tk.Label(self.right_panel, text=welcome_text, 
                                font=('Arial', 12), bg='white', justify=tk.LEFT)
        welcome_label.pack(pady=50, padx=50)
        
        # Statistics summary
        summary_frame = tk.Frame(self.right_panel, bg='white')
        summary_frame.pack(pady=20)
        
        tk.Label(summary_frame, text=f"Total Students: {len(self.students)}", 
                font=('Arial', 10), bg='white').pack()
        tk.Label(summary_frame, text=f"Classes Held: {len(self.class_dates)}", 
                font=('Arial', 10), bg='white').pack()
        
    def clear_right_panel(self):
        """Clear the right panel"""
        for widget in self.right_panel.winfo_children():
            widget.destroy()
            
    def update_status(self, message):
        """Update status bar"""
        self.status_label.config(text=message)
        
    def show_students(self):
        """Display all students"""
        self.clear_right_panel()
        self.update_status("Displaying all students")
        
        # Title
        title = tk.Label(self.right_panel, text="👥 ALL STUDENTS", 
                        font=('Arial', 16, 'bold'), bg='white')
        title.pack(pady=10)
        
        # Create treeview
        tree_frame = tk.Frame(self.right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tree_scroll = tk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.student_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set,
                                        columns=('ID', 'Name'), show='headings')
        
        # Configure columns
        self.student_tree.heading('ID', text='Student ID')
        self.student_tree.heading('Name', text='Student Name')
        
        self.student_tree.column('ID', width=100, anchor='center')
        self.student_tree.column('Name', width=200, anchor='w')
        
        # Add data
        for student_id, data in self.students.items():
            self.student_tree.insert('', 'end', values=(student_id, data['name']))
        
        self.student_tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=self.student_tree.yview)
        
        # Summary
        summary = tk.Label(self.right_panel, 
                          text=f"Total Students: {len(self.students)}", 
                          font=('Arial', 10), bg='white')
        summary.pack(pady=5)
        
    def mark_attendance(self):
        """Mark attendance for today"""
        current_time = datetime.datetime.now()
        date_str = current_time.strftime("%Y-%m-%d")
        time_str = current_time.strftime("%H:%M:%S")
        
        # Check if attendance already marked for today
        if date_str in self.class_dates:
            messagebox.showinfo("Already Marked", 
                               f"Attendance already marked for {date_str}")
            return
        
        self.clear_right_panel()
        self.update_status(f"Marking attendance for {date_str}")
        
        # Title
        title = tk.Label(self.right_panel, 
                        text=f"✓ MARK ATTENDANCE - {date_str} ({time_str})", 
                        font=('Arial', 16, 'bold'), bg='white')
        title.pack(pady=10)
        
        # Instructions
        tk.Label(self.right_panel, 
                text="Click on the status to toggle between Present/Absent", 
                font=('Arial', 10), bg='white').pack(pady=5)
        
        # Create attendance frame
        attendance_frame = tk.Frame(self.right_panel, bg='white')
        attendance_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Headers
        headers = tk.Frame(attendance_frame, bg='white')
        headers.pack(fill=tk.X, pady=5)
        
        tk.Label(headers, text="Student ID", font=('Arial', 11, 'bold'), 
                bg='white', width=10).pack(side=tk.LEFT, padx=5)
        tk.Label(headers, text="Student Name", font=('Arial', 11, 'bold'), 
                bg='white', width=20).pack(side=tk.LEFT, padx=5)
        tk.Label(headers, text="Status", font=('Arial', 11, 'bold'), 
                bg='white', width=15).pack(side=tk.LEFT, padx=5)
        
        # Create scrollable frame for students
        canvas = tk.Canvas(attendance_frame, bg='white', highlightthickness=0)
        scrollbar = tk.Scrollbar(attendance_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Store attendance status for each student
        self.attendance_status = {}
        
        # Add students to attendance marking
        for student_id, data in self.students.items():
            frame = tk.Frame(scrollable_frame, bg='white')
            frame.pack(fill=tk.X, pady=2)
            
            tk.Label(frame, text=student_id, font=('Arial', 10), 
                    bg='white', width=10).pack(side=tk.LEFT, padx=5)
            tk.Label(frame, text=data['name'], font=('Arial', 10), 
                    bg='white', width=20).pack(side=tk.LEFT, padx=5)
            
            # Status button
            status_btn = tk.Button(frame, text="Present ✓", 
                                  bg='#2ecc71', fg='white', font=('Arial', 10),
                                  width=12, relief=tk.RAISED)
            status_btn.pack(side=tk.LEFT, padx=5)
            
            # Store reference to button and initial status
            self.attendance_status[student_id] = {'button': status_btn, 'status': 'Present'}
            
            # Bind click event
            status_btn.config(command=lambda sid=student_id, btn=status_btn: 
                            self.toggle_attendance(sid, btn))
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Submit button
        submit_btn = tk.Button(self.right_panel, text="✅ Submit Attendance", 
                              font=('Arial', 12, 'bold'), bg='#27ae60', fg='white',
                              width=20, height=2, command=lambda: self.save_attendance(date_str, time_str))
        submit_btn.pack(pady=20)
        
    def toggle_attendance(self, student_id, button):
        """Toggle attendance status for a student"""
        current_status = self.attendance_status[student_id]['status']
        
        if current_status == 'Present':
            new_status = 'Absent'
            button.config(text="Absent ✗", bg='#e74c3c')
        else:
            new_status = 'Present'
            button.config(text="Present ✓", bg='#2ecc71')
        
        self.attendance_status[student_id]['status'] = new_status
        
    def save_attendance(self, date_str, time_str):
        """Save attendance records"""
        if not hasattr(self, 'attendance_status'):
            messagebox.showerror("Error", "No attendance data to save")
            return
        
        # Add date to class dates
        self.class_dates.append(date_str)
        
        # Save attendance for each student
        for student_id, info in self.attendance_status.items():
            status = info['status']
            
            # Update student records
            if status == 'Present':
                self.students[student_id]['present'] += 1
            else:
                self.students[student_id]['absent'] += 1
            
            # Add to attendance records
            self.attendance_records[student_id].append({
                'date': date_str,
                'time': time_str,
                'status': status
            })
        
        # Clear attendance status
        delattr(self, 'attendance_status')
        
        messagebox.showinfo("Success", f"Attendance saved for {date_str}")
        self.update_status(f"Attendance marked for {date_str}")
        self.show_welcome()
        
    def calculate_percentage(self, student_id):
        """Calculate attendance percentage for a student"""
        if len(self.class_dates) == 0:
            return 0
        
        student = self.students[student_id]
        total_classes = len(self.class_dates)
        present_count = student['present']
        
        return (present_count / total_classes) * 100 if total_classes > 0 else 0
        
    def show_absentees(self):
        """Display absentees list"""
        self.clear_right_panel()
        self.update_status("Showing absentees list")
        
        if len(self.class_dates) == 0:
            self.show_no_data_message("No attendance records found!")
            return
        
        # Title
        title = tk.Label(self.right_panel, text="⚠ ABSENTEES LIST", 
                        font=('Arial', 16, 'bold'), bg='white')
        title.pack(pady=10)
        
        # Create treeview
        tree_frame = tk.Frame(self.right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tree_scroll = tk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set,
                           columns=('ID', 'Name', 'Attendance %', 'Status'), show='headings')
        
        # Configure columns
        tree.heading('ID', text='Student ID')
        tree.heading('Name', text='Student Name')
        tree.heading('Attendance %', text='Attendance %')
        tree.heading('Status', text='Status')
        
        tree.column('ID', width=100, anchor='center')
        tree.column('Name', width=150, anchor='w')
        tree.column('Attendance %', width=100, anchor='center')
        tree.column('Status', width=100, anchor='center')
        
        # Add data
        absentees_found = False
        for student_id, data in self.students.items():
            percentage = self.calculate_percentage(student_id)
            
            if percentage < self.minimum_attendance:
                absentees_found = True
                status = "LOW"
                tag = 'red'
                
                tree.insert('', 'end', values=(student_id, data['name'], 
                                              f"{percentage:.2f}%", status),
                           tags=(tag,))
        
        if not absentees_found:
            tree.insert('', 'end', values=("", "All students have good attendance!", "", ""))
        
        # Configure tags
        tree.tag_configure('red', foreground='red')
        
        tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=tree.yview)
        
        # Legend
        legend = tk.Frame(self.right_panel, bg='white')
        legend.pack(pady=10)
        
        tk.Label(legend, text="⚠ Students with attendance below 75% are shown in red", 
                font=('Arial', 9), bg='white', fg='red').pack()
        
    def show_statistics(self):
        """Display attendance statistics"""
        self.clear_right_panel()
        self.update_status("Showing attendance statistics")
        
        if len(self.class_dates) == 0:
            self.show_no_data_message("No attendance records found!")
            return
        
        # Title
        title = tk.Label(self.right_panel, text="📊 ATTENDANCE STATISTICS", 
                        font=('Arial', 16, 'bold'), bg='white')
        title.pack(pady=10)
        
        # Summary frame
        summary_frame = tk.Frame(self.right_panel, bg='#ecf0f1', relief=tk.RAISED, bd=2)
        summary_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(summary_frame, 
                text=f"Total Classes: {self.total_classes} | Classes Held: {len(self.class_dates)} | Minimum Required: {self.minimum_attendance}%", 
                font=('Arial', 11, 'bold'), bg='#ecf0f1').pack(pady=10)
        
        # Create treeview
        tree_frame = tk.Frame(self.right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tree_scroll = tk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set,
                           columns=('ID', 'Name', 'Present', 'Absent', 'Attendance %', 'Status'), 
                           show='headings', height=15)
        
        # Configure columns
        columns = [('ID', 80), ('Name', 150), ('Present', 80), ('Absent', 80), 
                  ('Attendance %', 100), ('Status', 100)]
        
        for col, width in columns:
            tree.heading(col, text=col)
            tree.column(col, width=width, anchor='center')
        
        # Add data
        for student_id, data in self.students.items():
            percentage = self.calculate_percentage(student_id)
            
            # Determine status
            if percentage >= 90:
                status = "EXCELLENT"
                tag = 'green'
            elif percentage >= 75:
                status = "GOOD"
                tag = 'green'
            elif percentage >= 50:
                status = "WARNING"
                tag = 'orange'
            else:
                status = "LOW"
                tag = 'red'
            
            tree.insert('', 'end', values=(student_id, data['name'], 
                                          data['present'], data['absent'],
                                          f"{percentage:.2f}%", status),
                       tags=(tag,))
        
        # Configure tags
        tree.tag_configure('green', foreground='green')
        tree.tag_configure('orange', foreground='orange')
        tree.tag_configure('red', foreground='red')
        
        tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=tree.yview)
        
        # Calculate overall statistics
        total_presents = sum(data['present'] for data in self.students.values())
        total_absents = sum(data['absent'] for data in self.students.values())
        total_possible = len(self.students) * len(self.class_dates)
        overall_percentage = (total_presents / total_possible * 100) if total_possible > 0 else 0
        
        # Overall statistics
        overall_frame = tk.Frame(self.right_panel, bg='#34495e')
        overall_frame.pack(fill=tk.X, padx=20, pady=10)
        
        stats_text = f"Overall Statistics:  Present: {total_presents}  |  Absent: {total_absents}  |  Overall Attendance: {overall_percentage:.2f}%"
        tk.Label(overall_frame, text=stats_text, font=('Arial', 10, 'bold'), 
                bg='#34495e', fg='white').pack(pady=5)
        
    def show_ranking(self):
        """Display attendance ranking"""
        self.clear_right_panel()
        self.update_status("Showing attendance ranking")
        
        if len(self.class_dates) == 0:
            self.show_no_data_message("No attendance records found!")
            return
        
        # Title
        title = tk.Label(self.right_panel, text="🥇 ATTENDANCE RANKING", 
                        font=('Arial', 16, 'bold'), bg='white')
        title.pack(pady=10)
        
        # Create ranking data
        ranking_data = []
        for student_id, data in self.students.items():
            percentage = self.calculate_percentage(student_id)
            ranking_data.append({
                'id': student_id,
                'name': data['name'],
                'present': data['present'],
                'absent': data['absent'],
                'percentage': percentage
            })
        
        # Sort by percentage (descending)
        ranking_data.sort(key=lambda x: x['percentage'], reverse=True)
        
        # Create treeview
        tree_frame = tk.Frame(self.right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tree_scroll = tk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set,
                           columns=('Rank', 'ID', 'Name', 'Present', 'Absent', 'Attendance %'), 
                           show='headings', height=15)
        
        # Configure columns
        columns = [('Rank', 60), ('ID', 80), ('Name', 150), ('Present', 80), 
                  ('Absent', 80), ('Attendance %', 100)]
        
        for col, width in columns:
            tree.heading(col, text=col)
            tree.column(col, width=width, anchor='center')
        
        # Add data with ranking
        for rank, student in enumerate(ranking_data, 1):
            # Add medal emojis for top 3
            if rank == 1:
                rank_display = "🥇 1"
            elif rank == 2:
                rank_display = "🥈 2"
            elif rank == 3:
                rank_display = "🥉 3"
            else:
                rank_display = str(rank)
            
            # Determine tag based on rank
            if rank <= 3:
                tag = 'gold'
            elif student['percentage'] >= 75:
                tag = 'green'
            else:
                tag = 'red'
            
            tree.insert('', 'end', values=(rank_display, student['id'], student['name'],
                                          student['present'], student['absent'],
                                          f"{student['percentage']:.2f}%"),
                       tags=(tag,))
        
        # Configure tags
        tree.tag_configure('gold', foreground='#FFD700', font=('Arial', 10, 'bold'))
        tree.tag_configure('green', foreground='green')
        tree.tag_configure('red', foreground='red')
        
        tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=tree.yview)
        
    def show_full_report(self):
        """Display full report"""
        self.clear_right_panel()
        self.update_status("Generating full report")
        
        if len(self.class_dates) == 0:
            self.show_no_data_message("No attendance records found!")
            return
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.right_panel)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Summary
        summary_tab = tk.Frame(notebook, bg='white')
        notebook.add(summary_tab, text='📋 Summary')
        
        summary_text = scrolledtext.ScrolledText(summary_tab, wrap=tk.WORD, width=80, height=20)
        summary_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Generate summary text
        summary_content = f"""
        {'='*60}
        ATTENDANCE MANAGEMENT SYSTEM - FULL REPORT
        {'='*60}
        Report Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        COURSE INFORMATION:
        • Total Classes: {self.total_classes}
        • Classes Held: {len(self.class_dates)}
        • Minimum Required Attendance: {self.minimum_attendance}%
        
        CLASS DATES:
        {', '.join(self.class_dates)}
        
        OVERALL STATISTICS:
        • Total Students: {len(self.students)}
        • Total Present Marks: {sum(data['present'] for data in self.students.values())}
        • Total Absent Marks: {sum(data['absent'] for data in self.students.values())}
        
        STUDENT PERFORMANCE SUMMARY:
        """
        
        # Add student summary
        for student_id, data in self.students.items():
            percentage = self.calculate_percentage(student_id)
            projected = (data['present'] / self.total_classes) * 100
            
            summary_content += f"\n{student_id}: {data['name']}"
            summary_content += f"\n  Current: {percentage:.2f}% | Projected: {projected:.2f}%"
            
            if projected >= 75:
                summary_content += " ✓ (On track)"
            else:
                summary_content += " ⚠ (Below target)"
        
        summary_text.insert(tk.END, summary_content)
        summary_text.config(state=tk.DISABLED)
        
        # Tab 2: Detailed Records
        details_tab = tk.Frame(notebook, bg='white')
        notebook.add(details_tab, text='📝 Details')
        
        details_text = scrolledtext.ScrolledText(details_tab, wrap=tk.WORD, width=80, height=20)
        details_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Generate detailed text
        details_content = "DETAILED ATTENDANCE RECORDS:\n" + "="*60 + "\n\n"
        
        for student_id, data in self.students.items():
            details_content += f"\n{student_id}: {data['name']}\n"
            details_content += f"Present: {data['present']} | Absent: {data['absent']}\n"
            
            # Show attendance by date
            for record in self.attendance_records[student_id]:
                status_symbol = "✓" if record['status'] == 'Present' else "✗"
                details_content += f"  {record['date']} {record['time']}: {status_symbol}\n"
            
            details_content += "-"*40 + "\n"
        
        details_text.insert(tk.END, details_content)
        details_text.config(state=tk.DISABLED)
        
    def show_no_data_message(self, message):
        """Show message when no data is available"""
        msg_frame = tk.Frame(self.right_panel, bg='white')
        msg_frame.pack(expand=True)
        
        tk.Label(msg_frame, text=message, font=('Arial', 12), 
                bg='white', fg='red').pack(pady=20)
        
        tk.Label(msg_frame, text="Please mark attendance first using 'Mark Attendance' button", 
                font=('Arial', 10), bg='white').pack()
        
    def save_report(self):
        """Save report to file"""
        if len(self.class_dates) == 0:
            messagebox.showwarning("No Data", "No attendance data to save!")
            return
        
        filename = f"attendance_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        try:
            with open(filename, 'w') as file:
                file.write("="*80 + "\n")
                file.write(" " * 20 + "ATTENDANCE MANAGEMENT SYSTEM REPORT\n")
                file.write("="*80 + "\n\n")
                
                file.write(f"Report Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                file.write(f"Total Classes: {self.total_classes}\n")
                file.write(f"Classes Held: {len(self.class_dates)}\n")
                file.write(f"Minimum Required Attendance: {self.minimum_attendance}%\n\n")
                
                file.write("CLASS DATES:\n")
                file.write("-" * 40 + "\n")
                for date in self.class_dates:
                    file.write(f"{date}\n")
                
                file.write("\n" + "="*80 + "\n")
                file.write("STUDENT ATTENDANCE SUMMARY:\n")
                file.write("="*80 + "\n\n")
                
                file.write(f"{'ID':<8} {'Name':<20} {'Present':<8} {'Absent':<8} {'Attendance %':<12} {'Status':<10}\n")
                file.write("-" * 70 + "\n")
                
                for student_id, data in self.students.items():
                    percentage = self.calculate_percentage(student_id)
                    projected = (data['present'] / self.total_classes) * 100
                    
                    if percentage >= 75:
                        status = "PASS"
                    else:
                        status = "FAIL"
                    
                    file.write(f"{student_id:<8} {data['name']:<20} {data['present']:<8} {data['absent']:<8} {percentage:>6.2f}%{'':<5} {status}\n")
                
                # Projected attendance
                file.write("\n" + "="*80 + "\n")
                file.write("PROJECTED FINAL ATTENDANCE (Based on 40 classes):\n")
                file.write("="*80 + "\n\n")
                
                for student_id, data in self.students.items():
                    projected = (data['present'] / self.total_classes) * 100
                    file.write(f"{student_id}: {data['name']}: {projected:.2f}%")
                    
                    if projected >= 75:
                        file.write(" ✓ (Will meet requirement)\n")
                    else:
                        file.write(" ⚠ (May not meet requirement)\n")
            
            messagebox.showinfo("Success", f"Report saved to:\n{filename}")
            self.update_status(f"Report saved to {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = AttendanceSystemGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()