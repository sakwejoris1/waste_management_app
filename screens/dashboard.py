from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, NumericProperty

class DashboardScreen(Screen):
    """
    Dashboard Screen - Main landing page for the waste management app
    Shows welcome message, reward points, impact score, and quick actions
    """
    
    # Properties for dynamic data binding
    user_name = StringProperty("Sakwe Jovi")
    reward_points = NumericProperty(1250)
    impact_score = StringProperty("5kg CO₂")
    
    def __init__(self, **kwargs):
        super(DashboardScreen, self).__init__(**kwargs)
        
    def on_enter(self):
        """Called when the screen is displayed"""
        # Update reward points and impact score from database
        self.update_dashboard_data()
    
    def update_dashboard_data(self):
        """
        Fetch and update dashboard data from the database
        This will connect to PostgreSQL to get user's current points and impact
        """
        # TODO: Connect to PostgreSQL database
        # TODO: Query user's current reward points
        # TODO: Calculate user's environmental impact
        
        # For now, using placeholder data
        # self.ids.reward_points.text = str(self.reward_points)
        # self.ids.impact_score.text = self.impact_score
        pass
    
    def open_camera(self):
        """
        Open camera screen for AI waste identification
        This will trigger the TensorFlow/OpenCV waste classification
        """
        print("Opening camera for AI waste identification...")
        # TODO: Create camera screen and navigate to it
        # For now, show a message that camera will be implemented
        from kivy.uix.popup import Popup
        from kivy.uix.label import Label
        from kivy.uix.button import Button
        from kivy.uix.boxlayout import BoxLayout
        
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        content.add_widget(Label(
            text='📷 Camera Feature\n\nAI Waste Scanner will be implemented here.\n\nThis will use:\n- Camera capture\n- TensorFlow CNN model\n- OpenCV preprocessing\n- Waste classification',
            size_hint_y=0.8
        ))
        
        popup = Popup(
            title='Camera - Coming Soon',
            content=content,
            size_hint=(0.85, 0.5)
        )
        
        btn_ok = Button(text='OK', size_hint_y=0.2, on_release=popup.dismiss)
        content.add_widget(btn_ok)
        popup.open()
    
    def open_report(self):
        """
        Navigate to the Report Overflowing Bin screen
        Allows users to report bins that need collection
        """
        print("Opening report screen...")
        self.manager.current = 'report'
    
    def open_map(self):
        """
        Navigate to Collection Map screen
        Shows nearby collection points and bin locations
        """
        print("Opening collection map...")
        self.manager.current = 'map'
    
    def open_education(self):
        """
        Navigate to Educational Tips screen
        Provides information on proper waste disposal
        """
        print("Opening educational tips...")
        self.manager.current = 'education'
    
    def open_incentive(self):
        """
        Navigate to Incentive & Rewards screen
        Shows points, badges, and marketplace
        """
        print("Opening incentive screen...")
        self.manager.current = 'incentive'
    
    def show_notifications(self):
        """
        Display notifications popup
        Shows collection schedules, rewards earned, and system messages
        """
        print("Showing notifications...")
        # TODO: Create popup with notifications
        # TODO: Query database for user notifications
        # TODO: Show collection schedule reminders
        pass
    
    def add_reward_points(self, points):
        """
        Add points to user's reward balance
        Called after successful waste disposal or verified report
        
        Args:
            points (int): Number of points to add
        """
        self.reward_points += points
        # TODO: Update database with new points
        # TODO: Show success animation/message
        print(f"Added {points} points. New balance: {self.reward_points}")
    
    def update_impact_score(self, co2_saved):
        """
        Update environmental impact score
        
        Args:
            co2_saved (float): CO2 saved in kg
        """
        # TODO: Calculate and update impact score
        # TODO: Update database
        print(f"Impact updated: {co2_saved}kg CO₂ saved")