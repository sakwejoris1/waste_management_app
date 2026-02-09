from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class MapScreen(Screen):
    """
    Waste Collection Map Screen
    Displays collection points, overflowing bins, and illegal dump sites
    Allows users to navigate to locations and report new issues
    """
    
    def __init__(self, **kwargs):
        super(MapScreen, self).__init__(**kwargs)
        self.user_location = None
        self.collection_points = self.load_collection_points()
    
    def on_enter(self):
        """Called when screen is displayed"""
        self.get_user_location()
        self.load_map_markers()
    
    def load_collection_points(self):
        """
        Load all collection points from database
        In production, this would fetch from PostgreSQL with GPS coordinates
        """
        return [
            {
                'id': 1,
                'name': 'Great Soppo Collection Point',
                'address': 'Great soppo Buea',
                'latitude': 4.1615,
                'longitude': 9.2385,
                'type': 'collection',  # collection, overflowing, illegal
                'status': 'active',
                'capacity': 85,  # percentage
                'last_collection': '2 days ago'
            },
            {
                'id': 2,
                'name': 'Molyko Collection Point',
                'address': 'Molyko Buea',
                'latitude': 4.1575,
                'longitude': 9.2345,
                'type': 'collection',
                'status': 'active',
                'capacity': 45,
                'last_collection': '1 day ago'
            },
            {
                'id': 3,
                'name': 'Bonduma Collection Point',
                'address': 'Bonduma gate Buea',
                'latitude': 4.1525,
                'longitude': 9.2405,
                'type': 'collection',
                'status': 'active',
                'capacity': 60,
                'last_collection': '3 days ago'
            },
            {
                'id': 4,
                'name': 'Mile 16 Collection Point',
                'address': 'Mile 16 Buea',
                'latitude': 4.1645,
                'longitude': 9.2425,
                'type': 'collection',
                'status': 'active',
                'capacity': 70,
                'last_collection': '1 day ago'
            },
            {
                'id': 5,
                'name': 'Mile 17 Collection Point',
                'address': 'Mile 17 Buea',
                'latitude': 4.1665,
                'longitude': 9.2445,
                'type': 'collection',
                'status': 'active',
                'capacity': 30,
                'last_collection': 'Today'
            },
            {
                'id': 6,
                'name': 'Illegal Dumpsite Reported',
                'address': 'Near Buea Town',
                'latitude': 4.1595,
                'longitude': 9.2365,
                'type': 'illegal',
                'status': 'reported',
                'reported_by': 'User #234',
                'report_date': '3 days ago'
            }
        ]
    
    def get_user_location(self):
        """
        Get user's current GPS location
        In production, this would use actual GPS/location services
        """
        # TODO: Implement actual GPS location fetching
        # For now, using Buea coordinates as placeholder
        self.user_location = {
            'latitude': 4.1560,
            'longitude': 9.2370,
            'accuracy': 10  # meters
        }
        print(f"User location: {self.user_location}")
    
    def center_on_user_location(self):
        """
        Center map on user's current location
        """
        if not self.user_location:
            self.get_user_location()
        
        # TODO: Update map view to center on user_location
        print("Centering map on user location...")
        
        # Show user location indicator
        self.show_notification("Location centered on your position")
    
    def load_map_markers(self):
        """
        Load and display all markers on the map
        Different colors for different types:
        - Green: Normal collection points
        - Yellow: Overflowing bins
        - Red: Illegal dump sites
        """
        # TODO: Clear existing markers
        # TODO: Add markers for each location with appropriate color
        
        for point in self.collection_points:
            marker_color = self.get_marker_color(point['type'], point.get('capacity', 0))
            # TODO: Add marker to map at (latitude, longitude) with marker_color
            print(f"Adding marker: {point['name']} at ({point['latitude']}, {point['longitude']})")
    
    def get_marker_color(self, location_type, capacity):
        """
        Determine marker color based on location type and capacity
        
        Args:
            location_type (str): Type of location
            capacity (int): Bin capacity percentage
            
        Returns:
            tuple: RGBA color
        """
        if location_type == 'illegal':
            return (0.95, 0.15, 0.15, 1)  # Red
        elif location_type == 'collection':
            if capacity >= 80:
                return (0.95, 0.85, 0.15, 1)  # Yellow - overflowing
            else:
                return (0.4, 0.73, 0.42, 1)  # Green - normal
        else:
            return (0.4, 0.73, 0.42, 1)  # Default green
    
    def show_location_details(self, location_name):
        """
        Show detailed information popup for a location
        
        Args:
            location_name (str): Name of the location
        """
        # Find location by name
        location = next((p for p in self.collection_points if p['name'] == location_name), None)
        
        if not location:
            print(f"Location not found: {location_name}")
            return
        
        # Create popup content
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        
        # Location name
        name_label = Label(
            text=location['name'],
            font_size='18sp',
            bold=True,
            size_hint_y=0.2
        )
        content.add_widget(name_label)
        
        # Details
        details_box = BoxLayout(orientation='vertical', spacing=5, size_hint_y=0.5)
        
        details_box.add_widget(Label(
            text=f"📍 {location['address']}",
            font_size='13sp',
            halign='left',
            valign='top',
            text_size=(250, None),
            size_hint_y=None,
            height=30
        ))
        
        if location['type'] == 'collection':
            details_box.add_widget(Label(
                text=f"Capacity: {location['capacity']}%",
                font_size='13sp',
                halign='left',
                valign='top',
                text_size=(250, None),
                size_hint_y=None,
                height=30
            ))
            
            details_box.add_widget(Label(
                text=f"Last Collection: {location['last_collection']}",
                font_size='13sp',
                halign='left',
                valign='top',
                text_size=(250, None),
                size_hint_y=None,
                height=30
            ))
        elif location['type'] == 'illegal':
            details_box.add_widget(Label(
                text=f"⚠️ Reported: {location['report_date']}",
                font_size='13sp',
                halign='left',
                valign='top',
                text_size=(250, None),
                size_hint_y=None,
                height=30,
                color=(0.95, 0.15, 0.15, 1)
            ))
        
        content.add_widget(details_box)
        
        # Action buttons
        button_box = BoxLayout(size_hint_y=0.3, spacing=10)
        
        popup = Popup(
            title='Location Details',
            content=content,
            size_hint=(0.85, 0.5)
        )
        
        btn_navigate = Button(
            text='Navigate',
            on_release=lambda x: self.navigate_to_location(location['name'], location['address'])
        )
        
        btn_close = Button(
            text='Close',
            on_release=popup.dismiss
        )
        
        button_box.add_widget(btn_navigate)
        button_box.add_widget(btn_close)
        content.add_widget(button_box)
        
        popup.open()
    
    def navigate_to_location(self, name, address):
        """
        Open navigation to a specific location
        Opens Google Maps or system default map app
        
        Args:
            name (str): Location name
            address (str): Location address
        """
        # Find location details
        location = next((p for p in self.collection_points if p['name'] == name), None)
        
        if not location:
            return
        
        # TODO: Open navigation app with coordinates
        # For Android: Use plyer.gps or android-specific intent
        # For iOS: Use webbrowser to open Apple Maps
        
        print(f"Opening navigation to {name} at ({location['latitude']}, {location['longitude']})")
        
        # Calculate distance from user
        if self.user_location:
            distance = self.calculate_distance(
                self.user_location['latitude'],
                self.user_location['longitude'],
                location['latitude'],
                location['longitude']
            )
            self.show_notification(f"Navigation to {name}\nDistance: {distance:.2f} km")
        
        # TODO: Open external map app with URL scheme:
        # maps_url = f"geo:{location['latitude']},{location['longitude']}?q={name}"
        # webbrowser.open(maps_url)
    
    def calculate_distance(self, lat1, lon1, lat2, lon2):
        """
        Calculate distance between two GPS coordinates using Haversine formula
        
        Args:
            lat1, lon1: First coordinate
            lat2, lon2: Second coordinate
            
        Returns:
            float: Distance in kilometers
        """
        from math import radians, sin, cos, sqrt, atan2
        
        R = 6371  # Earth's radius in kilometers
        
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        distance = R * c
        
        return distance
    
    def open_report_screen(self):
        """
        Navigate to Report screen to report new issues
        """
        print("Opening report screen...")
        self.manager.current = 'report'
    
    def show_notification(self, message):
        """
        Show a brief notification message
        
        Args:
            message (str): Message to display
        """
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        content.add_widget(Label(text=message, size_hint_y=0.7))
        
        popup = Popup(
            title='',
            content=content,
            size_hint=(0.7, 0.3),
            auto_dismiss=True
        )
        
        btn_ok = Button(
            text='OK',
            size_hint_y=0.3,
            on_release=popup.dismiss
        )
        content.add_widget(btn_ok)
        
        popup.open()
    
    def filter_locations_by_type(self, location_type):
        """
        Filter displayed locations by type
        
        Args:
            location_type (str): 'collection', 'overflowing', 'illegal', or 'all'
        """
        # TODO: Update UI to show only filtered locations
        filtered = self.collection_points
        
        if location_type != 'all':
            filtered = [p for p in self.collection_points if p['type'] == location_type]
        
        print(f"Filtering locations: {location_type} - Found {len(filtered)} locations")
        # TODO: Update location list UI
    
    def go_back(self):
        """Navigate back to dashboard"""
        self.manager.current = 'dashboard'