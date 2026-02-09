from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from datetime import datetime

class ReportScreen(Screen):
    """
    Report Waste Issue Screen
    Allows users to report overflowing bins, illegal dumping sites, or other waste issues
    Automatically captures GPS location
    """
    
    def __init__(self, **kwargs):
        super(ReportScreen, self).__init__(**kwargs)
        self.current_location = None
    
    def on_enter(self):
        """Called when screen is displayed"""
        self.capture_gps_location()
    
    def capture_gps_location(self):
        """
        Capture user's current GPS location
        In production, this would use actual GPS/location services
        """
        # TODO: Implement actual GPS location capture using plyer or android APIs
        # from plyer import gps
        # gps.configure(on_location=self.on_gps_location)
        # gps.start()
        
        # For now, using placeholder location (Buea coordinates)
        self.current_location = {
            'latitude': 4.1561,
            'longitude': 9.2325,
            'accuracy': 10,  # meters
            'city': 'Buea',
            'country': 'Cameroon',
            'timestamp': datetime.now()
        }
        
        # Update UI with location
        self.update_location_display()
        
        print(f"GPS Location captured: {self.current_location}")
    
    def on_gps_location(self, **kwargs):
        """
        Callback for GPS location updates
        Called by GPS service when location is available
        
        Args:
            **kwargs: GPS data including lat, lon, accuracy
        """
        self.current_location = {
            'latitude': kwargs.get('lat'),
            'longitude': kwargs.get('lon'),
            'accuracy': kwargs.get('accuracy'),
            'timestamp': datetime.now()
        }
        
        # Reverse geocode to get city/country name
        self.reverse_geocode()
        
        self.update_location_display()
    
    def reverse_geocode(self):
        """
        Convert GPS coordinates to human-readable location name
        In production, would use geocoding API (Google Maps, OpenStreetMap)
        """
        # TODO: Implement actual reverse geocoding
        # For now, defaulting to Buea, Cameroon
        self.current_location['city'] = 'Buea'
        self.current_location['country'] = 'Cameroon'
    
    def update_location_display(self):
        """Update the GPS coordinates display in the UI"""
        if not self.current_location:
            return
        
        lat = self.current_location['latitude']
        lon = self.current_location['longitude']
        
        # Format coordinates
        lat_dir = 'N' if lat >= 0 else 'S'
        lon_dir = 'E' if lon >= 0 else 'W'
        
        coord_text = f"{abs(lat):.4f}° {lat_dir}, {abs(lon):.4f}° {lon_dir}"
        location_text = f"{self.current_location.get('city', 'Unknown')}, {self.current_location.get('country', 'Unknown')}"
        
        # Update UI labels
        try:
            self.ids.gps_coordinates.text = coord_text
            self.ids.location_name.text = location_text
        except:
            # IDs might not be available yet
            pass
    
    def validate_report(self, description):
        """
        Validate report data before submission
        
        Args:
            description (str): Issue description
            
        Returns:
            tuple: (is_valid, error_message)
        """
        # Check if description is provided
        if not description or len(description.strip()) < 10:
            return False, "Please provide a detailed description (at least 10 characters)"
        
        # Check if location is available
        if not self.current_location:
            return False, "Location not available. Please enable GPS and try again."
        
        # Check location accuracy
        if self.current_location.get('accuracy', 100) > 50:
            return False, "GPS accuracy is too low. Please wait for better signal."
        
        return True, ""
    
    def submit_report(self):
        """
        Submit the waste issue report to database
        Awards points to user for reporting
        """
        # Get description from text input
        description = self.ids.issue_description.text
        
        # Validate report
        is_valid, error_message = self.validate_report(description)
        
        if not is_valid:
            self.show_error_dialog(error_message)
            return
        
        # Prepare report data
        report_data = {
            'user_id': self.get_current_user_id(),
            'description': description.strip(),
            'latitude': self.current_location['latitude'],
            'longitude': self.current_location['longitude'],
            'accuracy': self.current_location['accuracy'],
            'location_name': f"{self.current_location.get('city')}, {self.current_location.get('country')}",
            'timestamp': datetime.now().isoformat(),
            'status': 'pending',  # pending, verified, resolved
            'type': self.classify_report_type(description)
        }
        
        # TODO: Submit to database
        success = self.save_report_to_database(report_data)
        
        if success:
            # Award points to user
            self.award_reporting_points()
            
            # Show success message
            self.show_success_dialog()
            
            # Clear form
            self.ids.issue_description.text = ''
            
            print(f"Report submitted successfully: {report_data}")
        else:
            self.show_error_dialog("Failed to submit report. Please try again.")
    
    def classify_report_type(self, description):
        """
        Automatically classify report type based on description
        Uses keyword matching (could be enhanced with NLP/AI)
        
        Args:
            description (str): Report description
            
        Returns:
            str: Report type (overflowing, illegal_dumping, maintenance, other)
        """
        desc_lower = description.lower()
        
        if any(word in desc_lower for word in ['overflow', 'full', 'overflowing']):
            return 'overflowing'
        elif any(word in desc_lower for word in ['illegal', 'dump', 'dumping', 'littering']):
            return 'illegal_dumping'
        elif any(word in desc_lower for word in ['broken', 'damaged', 'maintenance', 'repair']):
            return 'maintenance'
        else:
            return 'other'
    
    def save_report_to_database(self, report_data):
        """
        Save report to PostgreSQL database
        
        Args:
            report_data (dict): Report information
            
        Returns:
            bool: Success status
        """
        # TODO: Implement actual database insertion
        # import psycopg2
        # conn = psycopg2.connect(...)
        # cursor = conn.cursor()
        # cursor.execute("""
        #     INSERT INTO reports (user_id, description, latitude, longitude, ...)
        #     VALUES (%s, %s, %s, %s, ...)
        # """, (report_data['user_id'], ...))
        # conn.commit()
        
        print(f"Saving report to database: {report_data}")
        return True  # Simulating success
    
    def award_reporting_points(self):
        """
        Award points to user for submitting a report
        Standard: 50 points for verified reports
        """
        points = 50
        
        # TODO: Update user's points in database
        # TODO: Trigger notification about points earned
        
        print(f"Awarded {points} points for reporting")
    
    def get_current_user_id(self):
        """
        Get the current logged-in user's ID
        
        Returns:
            int: User ID
        """
        # TODO: Get from session/authentication system
        return 1  # Placeholder
    
    def show_success_dialog(self):
        """Show success message after report submission"""
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        
        success_icon = Label(
            text='✅',
            font_size='48sp',
            size_hint_y=0.3
        )
        content.add_widget(success_icon)
        
        message = Label(
            text='Report Submitted Successfully!\n\n+50 Points Earned\n\nThank you for keeping Buea clean!',
            font_size='14sp',
            size_hint_y=0.5,
            halign='center',
            valign='middle',
            text_size=(250, None)
        )
        content.add_widget(message)
        
        popup = Popup(
            title='Success',
            content=content,
            size_hint=(0.8, 0.5)
        )
        
        btn_ok = Button(
            text='OK',
            size_hint_y=0.2,
            on_release=lambda x: self.on_success_close(popup)
        )
        content.add_widget(btn_ok)
        
        popup.open()
    
    def on_success_close(self, popup):
        """
        Called when success dialog is closed
        Returns to map or dashboard
        """
        popup.dismiss()
        # Return to dashboard or map
        self.manager.current = 'dashboard'
    
    def show_error_dialog(self, message):
        """
        Show error message
        
        Args:
            message (str): Error message to display
        """
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        
        error_icon = Label(
            text='⚠️',
            font_size='48sp',
            size_hint_y=0.3
        )
        content.add_widget(error_icon)
        
        msg_label = Label(
            text=message,
            font_size='13sp',
            size_hint_y=0.5,
            halign='center',
            valign='middle',
            text_size=(250, None)
        )
        content.add_widget(msg_label)
        
        popup = Popup(
            title='Error',
            content=content,
            size_hint=(0.8, 0.4)
        )
        
        btn_ok = Button(
            text='OK',
            size_hint_y=0.2,
            on_release=popup.dismiss
        )
        content.add_widget(btn_ok)
        
        popup.open()
    
    def close_report(self):
        """Close report screen and return to previous screen"""
        # Return to map screen (where user likely came from)
        self.manager.current = 'map'
    
    def on_leave(self):
        """Called when leaving the screen"""
        # Stop GPS tracking to save battery
        # TODO: gps.stop()
        pass