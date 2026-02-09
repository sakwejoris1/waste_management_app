from kivy.uix.screenmanager import Screen
from kivy.properties import NumericProperty, DictProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class IncentiveScreen(Screen):
    """
    Incentive & Rewards Screen
    Displays user's points, badges, marketplace items, and environmental impact
    """
    
    # Properties for dynamic data
    total_points = NumericProperty(1250)
    current_level = NumericProperty(3)
    items_scanned = NumericProperty(47)
    waste_diverted = NumericProperty(12)  # in kg
    
    # User badges (earned badges)
    user_badges = DictProperty({
        'first_scan': True,
        'week_warrior': True,
        'eco_champ': True,
        'master_recycle': False
    })
    
    def __init__(self, **kwargs):
        super(IncentiveScreen, self).__init__(**kwargs)
        self.marketplace_items = self.load_marketplace_items()
    
    def on_enter(self):
        """Called when screen is displayed"""
        self.update_points_display()
        self.update_impact_stats()
    
    def load_marketplace_items(self):
        """
        Load available marketplace items
        In production, this would fetch from database
        """
        return [
            {
                'id': 'restaurant',
                'name': '5% Discount at Ngiforbi Resto',
                'description': 'Enjoy a meal with savings',
                'cost': 500,
                'icon': '🍽️',
                'type': 'discount'
            },
            {
                'id': 'badge',
                'name': 'Community Clean-up Badge',
                'description': 'Show your dedication',
                'cost': 500,
                'icon': '🏆',
                'type': 'badge'
            },
            {
                'id': 'market',
                'name': '10% Discount at Local Market',
                'description': 'Save on groceries',
                'cost': 800,
                'icon': '🛒',
                'type': 'discount'
            },
            {
                'id': 'tshirt',
                'name': 'Eco Warrior T-Shirt',
                'description': 'Limited Edition Design',
                'cost': 800,
                'icon': '👕',
                'type': 'merchandise'
            }
        ]
    
    def update_points_display(self):
        """Update the total balance display"""
        # TODO: Fetch current points from database
        # self.total_points = fetch_user_points()
        pass
    
    def update_impact_stats(self):
        """Update environmental impact statistics"""
        # TODO: Fetch from database
        # self.items_scanned = fetch_scanned_count()
        # self.waste_diverted = calculate_waste_diverted()
        pass
    
    def calculate_level_progress(self):
        """
        Calculate progress to next level
        Level system: Level 1 (0-500), Level 2 (500-1000), Level 3 (1000-1750), etc.
        """
        level_thresholds = [0, 500, 1000, 1750, 2500, 3500, 5000]
        
        for i, threshold in enumerate(level_thresholds):
            if self.total_points >= threshold:
                self.current_level = i + 1
            else:
                break
        
        # Calculate points needed for next level
        next_threshold = level_thresholds[self.current_level]
        points_needed = next_threshold - self.total_points
        
        return points_needed
    
    def redeem_reward(self, item_id, cost):
        """
        Handle reward redemption
        
        Args:
            item_id (str): ID of the item to redeem
            cost (int): Cost in points
        """
        if self.total_points >= cost:
            # Show confirmation dialog
            self.show_redemption_confirmation(item_id, cost)
        else:
            # Show insufficient points message
            self.show_insufficient_points_dialog(cost)
    
    def show_redemption_confirmation(self, item_id, cost):
        """
        Show confirmation dialog before redeeming
        
        Args:
            item_id (str): ID of item to redeem
            cost (int): Cost in points
        """
        # Find item details
        item = next((i for i in self.marketplace_items if i['id'] == item_id), None)
        
        if not item:
            return
        
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        content.add_widget(Label(
            text=f"Redeem {item['name']} for {cost} points?",
            size_hint_y=0.7
        ))
        
        buttons = BoxLayout(size_hint_y=0.3, spacing=10)
        
        popup = Popup(
            title='Confirm Redemption',
            content=content,
            size_hint=(0.8, 0.3)
        )
        
        def confirm_redemption(instance):
            self.process_redemption(item_id, cost)
            popup.dismiss()
        
        def cancel(instance):
            popup.dismiss()
        
        btn_confirm = Button(text='Confirm', on_release=confirm_redemption)
        btn_cancel = Button(text='Cancel', on_release=cancel)
        
        buttons.add_widget(btn_cancel)
        buttons.add_widget(btn_confirm)
        content.add_widget(buttons)
        
        popup.open()
    
    def process_redemption(self, item_id, cost):
        """
        Process the actual redemption
        
        Args:
            item_id (str): ID of item
            cost (int): Cost in points
        """
        # Deduct points
        self.total_points -= cost
        
        # TODO: Update database
        # TODO: Generate redemption code/voucher
        # TODO: Send notification to user
        
        # Show success message
        self.show_success_dialog(item_id)
        
        print(f"Redeemed {item_id} for {cost} points. New balance: {self.total_points}")
    
    def show_insufficient_points_dialog(self, required_points):
        """
        Show dialog when user has insufficient points
        
        Args:
            required_points (int): Required points for item
        """
        deficit = required_points - self.total_points
        
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        content.add_widget(Label(
            text=f"You need {deficit} more points to redeem this item.\n\nCurrent balance: {self.total_points}\nRequired: {required_points}",
            size_hint_y=0.7
        ))
        
        popup = Popup(
            title='Insufficient Points',
            content=content,
            size_hint=(0.8, 0.3)
        )
        
        btn_ok = Button(
            text='OK',
            size_hint_y=0.3,
            on_release=popup.dismiss
        )
        content.add_widget(btn_ok)
        
        popup.open()
    
    def show_success_dialog(self, item_id):
        """
        Show success message after redemption
        
        Args:
            item_id (str): ID of redeemed item
        """
        item = next((i for i in self.marketplace_items if i['id'] == item_id), None)
        
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        content.add_widget(Label(
            text=f"🎉 Successfully redeemed!\n\n{item['name']}\n\nCheck your notifications for details.",
            size_hint_y=0.7
        ))
        
        popup = Popup(
            title='Success',
            content=content,
            size_hint=(0.8, 0.35)
        )
        
        btn_ok = Button(
            text='OK',
            size_hint_y=0.3,
            on_release=popup.dismiss
        )
        content.add_widget(btn_ok)
        
        popup.open()
    
    def unlock_badge(self, badge_id):
        """
        Unlock a new badge for the user
        
        Args:
            badge_id (str): ID of the badge to unlock
        """
        if badge_id in self.user_badges:
            self.user_badges[badge_id] = True
            # TODO: Update database
            # TODO: Show achievement notification
            print(f"Badge unlocked: {badge_id}")
    
    def check_badge_criteria(self):
        """
        Check if user has met criteria for new badges
        Called after each waste disposal action
        """
        # First Scan badge - earned after first waste identification
        if self.items_scanned >= 1 and not self.user_badges.get('first_scan'):
            self.unlock_badge('first_scan')
        
        # Week Warrior - scanned waste 7 days in a row
        # TODO: Check consecutive days from database
        
        # Eco Champ - reached 1000 points
        if self.total_points >= 1000 and not self.user_badges.get('eco_champ'):
            self.unlock_badge('eco_champ')
        
        # Master Recycle - diverted 50kg of waste
        if self.waste_diverted >= 50 and not self.user_badges.get('master_recycle'):
            self.unlock_badge('master_recycle')
    
    def add_points(self, points, reason=""):
        """
        Add points to user's balance
        
        Args:
            points (int): Number of points to add
            reason (str): Reason for points (for logging)
        """
        self.total_points += points
        # TODO: Update database
        # TODO: Log transaction
        print(f"Added {points} points. Reason: {reason}. New balance: {self.total_points}")
        
        # Check if new badges should be unlocked
        self.check_badge_criteria()
    
    def go_back(self):
        """Navigate back to dashboard"""
        self.manager.current = 'dashboard'