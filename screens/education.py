from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

class EducationScreen(Screen):
 
    def __init__(self, **kwargs):
        super(EducationScreen, self).__init__(**kwargs)
        self.all_resources = self.load_all_resources()
        self.category_info = self.load_category_info()
    
    def load_all_resources(self):
        """
        Load all educational resources (articles and videos)
        In production, this would fetch from database or CMS
        """
        return [
            {
                'id': 'source_segregation',
                'type': 'article',
                'title': 'Why Source Segregation Matters',
                'description': 'Learn how separating waste at home helps the environment and community.',
                'duration': '3 min read',
                'content': '''Source segregation is the practice of separating different types of waste at the point of generation - your home or business.

Why it matters:
1. Reduces contamination in recycling streams
2. Makes waste processing more efficient
3. Reduces environmental pollution
4. Saves money in waste management
5. Creates jobs in recycling industry

In Buea, proper source segregation means:
- Organic waste (food scraps, garden waste) → Green bin
- Plastic, paper, metal → Recycling bin
- Hazardous waste (batteries, chemicals) → Special collection points
- General waste → Regular bin

Start today by having separate bins at home!''',
                'categories': ['organic', 'plastic', 'metal', 'hazardous']
            },
            {
                'id': 'recycled_plastic',
                'type': 'video',
                'title': 'The Journey of Recycled Plastic',
                'description': 'Follow a plastic bottle from your bin to its new life as a product.',
                'duration': '4 min watch',
                'url': 'https://example.com/videos/plastic-journey',
                'content': '''This video shows the complete recycling journey:

1. Collection from your bin
2. Sorting at recycling facility
3. Cleaning and shredding
4. Melting and reforming
5. Manufacturing new products

Plastic bottles can become:
- New bottles
- Clothing fibers
- Carpet
- Furniture
- Building materials

One plastic bottle can be recycled up to 7 times!''',
                'categories': ['plastic']
            },
            {
                'id': 'reducing_waste_buea',
                'type': 'article',
                'title': 'Reducing Waste in Buea: Community Tips',
                'description': 'Practical tips from your neighbors on minimizing household waste.',
                'duration': '2 min read',
                'content': '''Tips from Buea residents:

1. Shopping:
   - Bring reusable bags to the market
   - Buy in bulk to reduce packaging
   - Choose products with minimal packaging

2. At Home:
   - Use refillable water bottles
   - Compost kitchen scraps
   - Repair items instead of replacing
   - Donate items you no longer need

3. In the Community:
   - Participate in community clean-up days
   - Share tools and equipment with neighbors
   - Support local businesses that use eco-friendly packaging

Small changes by many people create big impact!''',
                'categories': ['organic', 'plastic']
            },
            {
                'id': 'illegal_dumping',
                'type': 'video',
                'title': 'The Impact of Illegal Dumping',
                'description': 'Understanding how improper waste disposal affects our environment.',
                'duration': '6 min watch',
                'url': 'https://example.com/videos/illegal-dumping',
                'content': '''This documentary explores:

Effects of illegal dumping in Buea:
- Pollutes water sources
- Creates breeding grounds for disease
- Harms wildlife
- Reduces property values
- Costs taxpayers money for cleanup

Legal consequences:
- Fines up to 500,000 FCFA
- Community service
- Criminal charges for repeat offenders

What you can do:
- Use designated collection points
- Report illegal dumping to authorities
- Educate others about proper disposal
- Use this app to find proper disposal locations''',
                'categories': ['hazardous']
            }
        ]
    
    def load_category_info(self):
        """Load detailed information about each waste category"""
        return {
            'organic': {
                'name': 'Organic Waste',
                'icon': '🍃',
                'color': (0.4, 0.73, 0.42, 1),
                'description': 'Biodegradable waste from plants and animals',
                'examples': [
                    'Food scraps and leftovers',
                    'Fruit and vegetable peels',
                    'Coffee grounds and tea bags',
                    'Garden waste (leaves, grass)',
                    'Eggshells',
                    'Expired food items'
                ],
                'disposal': 'Use green bins or start composting at home',
                'benefits': 'Can be turned into nutrient-rich compost for gardens'
            },
            'plastic': {
                'name': 'Plastic Waste',
                'icon': '💧',
                'color': (0.25, 0.55, 0.95, 1),
                'description': 'Recyclable plastic materials',
                'examples': [
                    'Plastic bottles and containers',
                    'Plastic bags and wrapping',
                    'Yogurt containers',
                    'Shampoo bottles',
                    'Plastic cups and utensils',
                    'Food packaging'
                ],
                'disposal': 'Rinse and place in recycling bin',
                'benefits': 'Can be recycled into new products multiple times'
            },
            'metal': {
                'name': 'Metal Waste',
                'icon': '⚡',
                'color': (0.95, 0.85, 0.15, 1),
                'description': 'Recyclable metal items',
                'examples': [
                    'Aluminum cans',
                    'Tin cans',
                    'Metal bottle caps',
                    'Small metal items',
                    'Foil and foil containers',
                    'Empty aerosol cans'
                ],
                'disposal': 'Clean and place in recycling bin',
                'benefits': 'Metal can be recycled indefinitely without losing quality'
            },
            'hazardous': {
                'name': 'Hazardous Waste',
                'icon': '🗑️',
                'color': (0.95, 0.15, 0.15, 1),
                'description': 'Dangerous materials requiring special handling',
                'examples': [
                    'Batteries (all types)',
                    'Paint and solvents',
                    'Motor oil',
                    'Cleaning chemicals',
                    'Pesticides',
                    'Electronics'
                ],
                'disposal': 'Take to special collection points - NEVER regular trash',
                'benefits': 'Prevents soil and water contamination'
            }
        }
    
    def search_resources(self, query):
        """
        Filter resources based on search query
        
        Args:
            query (str): Search text
        """
        if not query or len(query) < 2:
            # Show all resources if query is empty
            return
        
        query = query.lower()
        filtered = [r for r in self.all_resources 
                   if query in r['title'].lower() 
                   or query in r['description'].lower()]
        
        print(f"Found {len(filtered)} resources matching '{query}'")
        # TODO: Update UI to show only filtered resources
    
    def show_category_info(self, category):
        """
        Display detailed information about a waste category
        
        Args:
            category (str): Category ID (organic, plastic, metal, hazardous)
        """
        if category not in self.category_info:
            return
        
        info = self.category_info[category]
        
        # Create popup content
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        
        # Scrollable content
        scroll = ScrollView()
        details = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None, padding=[0, 10])
        details.bind(minimum_height=details.setter('height'))
        
        # Category name and icon
        header = Label(
            text=f"{info['icon']} {info['name']}",
            font_size='20sp',
            bold=True,
            size_hint_y=None,
            height=40,
            color=info['color']
        )
        details.add_widget(header)
        
        # Description
        desc = Label(
            text=info['description'],
            font_size='13sp',
            size_hint_y=None,
            height=40,
            halign='left',
            valign='top',
            text_size=(300, None)
        )
        desc.bind(texture_size=desc.setter('size'))
        details.add_widget(desc)
        
        # Examples
        examples_label = Label(
            text='Examples:',
            font_size='14sp',
            bold=True,
            size_hint_y=None,
            height=30,
            halign='left',
            valign='top',
            text_size=(300, None)
        )
        details.add_widget(examples_label)
        
        for example in info['examples']:
            ex = Label(
                text=f'• {example}',
                font_size='12sp',
                size_hint_y=None,
                height=25,
                halign='left',
                valign='top',
                text_size=(300, None)
            )
            details.add_widget(ex)
        
        # Disposal method
        disposal = Label(
            text=f"\nHow to dispose:\n{info['disposal']}",
            font_size='13sp',
            bold=True,
            size_hint_y=None,
            height=60,
            halign='left',
            valign='top',
            text_size=(300, None),
            color=(0.2, 0.6, 0.2, 1)
        )
        details.add_widget(disposal)
        
        # Benefits
        benefits = Label(
            text=f"\nEnvironmental benefit:\n{info['benefits']}",
            font_size='12sp',
            size_hint_y=None,
            height=60,
            halign='left',
            valign='top',
            text_size=(300, None)
        )
        details.add_widget(benefits)
        
        scroll.add_widget(details)
        content.add_widget(scroll)
        
        # Close button
        btn_close = Button(
            text='Close',
            size_hint_y=0.15,
            on_release=lambda x: popup.dismiss()
        )
        content.add_widget(btn_close)
        
        popup = Popup(
            title=f'{info["name"]} Information',
            content=content,
            size_hint=(0.9, 0.8)
        )
        popup.open()
    
    def open_resource(self, resource_type, resource_id):
        """
        Open and display a learning resource (article or video)
        
        Args:
            resource_type (str): 'article' or 'video'
            resource_id (str): Resource identifier
        """
        # Find the resource
        resource = next((r for r in self.all_resources if r['id'] == resource_id), None)
        
        if not resource:
            print(f"Resource not found: {resource_id}")
            return
        
        # Create popup to display resource
        content = BoxLayout(orientation='vertical', spacing=10, padding=15)
        
        # Scrollable content
        scroll = ScrollView()
        details = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None, padding=[0, 10])
        details.bind(minimum_height=details.setter('height'))
        
        # Title
        title = Label(
            text=resource['title'],
            font_size='18sp',
            bold=True,
            size_hint_y=None,
            height=50,
            halign='left',
            valign='top',
            text_size=(300, None)
        )
        title.bind(texture_size=title.setter('size'))
        details.add_widget(title)
        
        # Duration
        duration = Label(
            text=f"⏱️ {resource['duration']}",
            font_size='12sp',
            size_hint_y=None,
            height=30,
            halign='left',
            valign='top',
            text_size=(300, None),
            color=(0.5, 0.5, 0.5, 1)
        )
        details.add_widget(duration)
        
        # Content
        content_text = Label(
            text=resource['content'],
            font_size='13sp',
            size_hint_y=None,
            halign='left',
            valign='top',
            text_size=(300, None)
        )
        content_text.bind(texture_size=content_text.setter('size'))
        details.add_widget(content_text)
        
        # If video, show video player placeholder
        if resource_type == 'video':
            video_note = Label(
                text=f"\n🎬 Video URL: {resource.get('url', 'N/A')}\n\n(Video player would load here in production)",
                font_size='12sp',
                size_hint_y=None,
                height=80,
                halign='center',
                valign='middle',
                text_size=(300, None),
                color=(0.2, 0.5, 0.8, 1)
            )
            details.add_widget(video_note)
        
        scroll.add_widget(details)
        content.add_widget(scroll)
        
        # Close button
        btn_close = Button(
            text='Close',
            size_hint_y=0.15,
            on_release=lambda x: popup.dismiss()
        )
        content.add_widget(btn_close)
        
        popup = Popup(
            title=f'{"📄 Article" if resource_type == "article" else "🎬 Video"}',
            content=content,
            size_hint=(0.95, 0.85)
        )
        popup.open()
        
        # TODO: Track that user viewed this resource
        # TODO: Award points for completing educational content
        print(f"User opened {resource_type}: {resource['title']}")
    
    def go_back(self):
        """Navigate back to dashboard"""
        self.manager.current = 'dashboard'