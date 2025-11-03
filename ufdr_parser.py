"""
UFDR Parser - JSON Data Handler
This file handles reading and processing UFDR JSON data.

For beginners: Think of this as a translator. It takes the complex JSON data
and breaks it down into simple pieces that the AI can understand.
"""

import json
from typing import Dict, List, Any, Optional
from datetime import datetime


class UFDRParser:
    """
    A class to parse and extract information from UFDR JSON reports.
    
    What is a class? Think of it as a blueprint for creating objects.
    This class knows how to read UFDR data and extract specific information.
    """
    
    def __init__(self, json_data: Dict[str, Any]):
        """
        Initialize the parser with JSON data.
        
        Args:
            json_data: The UFDR report as a Python dictionary
        """
        self.data = json_data
        self._validate_structure()
    
    def _validate_structure(self):
        """
        Check if the JSON has the expected structure.
        This helps catch errors early.
        """
        # Check if basic sections exist
        required_sections = ['device_info', 'extraction_info']
        for section in required_sections:
            if section not in self.data:
                print(f"Warning: '{section}' not found in UFDR data")
    
    def get_device_info(self) -> Dict[str, Any]:
        """
        Get information about the device (phone/tablet) that was analyzed.
        
        Returns:
            Dictionary containing device details like model, manufacturer, etc.
        """
        return self.data.get('device_info', {})
    
    def get_extraction_info(self) -> Dict[str, Any]:
        """
        Get information about when and how the data was extracted.
        
        Returns:
            Dictionary containing extraction details
        """
        return self.data.get('extraction_info', {})
    
    def get_call_logs(self) -> List[Dict[str, Any]]:
        """
        Get all call logs from the report.
        
        Returns:
            List of call log entries
        """
        return self.data.get('call_logs', [])
    
    def get_messages(self) -> List[Dict[str, Any]]:
        """
        Get all messages (SMS, WhatsApp, etc.) from the report.
        
        Returns:
            List of message entries
        """
        return self.data.get('messages', [])
    
    def get_contacts(self) -> List[Dict[str, Any]]:
        """
        Get all contacts from the report.
        
        Returns:
            List of contact entries
        """
        return self.data.get('contacts', [])
    
    def get_media(self) -> List[Dict[str, Any]]:
        """
        Get all media files (images, videos, audio) from the report.
        
        Returns:
            List of media file entries
        """
        return self.data.get('media', [])
    
    def get_apps(self) -> List[Dict[str, Any]]:
        """
        Get all installed applications from the report.
        
        Returns:
            List of application entries
        """
        return self.data.get('installed_apps', [])
    
    def get_location_history(self) -> List[Dict[str, Any]]:
        """
        Get location history from the report.
        
        Returns:
            List of location history entries
        """
        return self.data.get('location_history', [])
    
    def get_browser_history(self) -> List[Dict[str, Any]]:
        """
        Get browser history from the report.
        
        Returns:
            List of browser history entries
        """
        return self.data.get('browser_history', [])
    
    def get_accounts(self) -> List[Dict[str, Any]]:
        """
        Get user accounts from the report.
        
        Returns:
            List of account entries
        """
        return self.data.get('accounts', [])
    
    def get_wifi_networks(self) -> List[Dict[str, Any]]:
        """
        Get WiFi networks from the report.
        
        Returns:
            List of WiFi network entries
        """
        return self.data.get('wifi_networks', [])
    
    def get_calendar_events(self) -> List[Dict[str, Any]]:
        """
        Get calendar events from the report.
        
        Returns:
            List of calendar event entries
        """
        return self.data.get('calendar_events', [])
    
    def get_locations_from_media(self) -> List[Dict[str, Any]]:
        """
        Extract GPS location data from media files (photos/videos).
        
        Returns:
            List of media items with GPS location data
        """
        media_with_location = []
        for item in self.get_media():
            if 'gps_location' in item:
                media_with_location.append({
                    'filename': item.get('filename', 'Unknown'),
                    'type': item.get('type', 'Unknown'),
                    'timestamp': item.get('created_date', 'Unknown'),
                    'location': item['gps_location']
                })
        return media_with_location
    
    def search_by_date_range(self, start_date: str, end_date: str, 
                            data_type: str = 'all') -> Dict[str, List]:
        """
        Search for data within a specific date range.
        
        Args:
            start_date: Start date in format 'YYYY-MM-DD'
            end_date: End date in format 'YYYY-MM-DD'
            data_type: Type of data to search ('call_logs', 'messages', or 'all')
        
        Returns:
            Dictionary with filtered results
        """
        results = {}
        
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            end = datetime.strptime(end_date, '%Y-%m-%d')
            
            if data_type in ['call_logs', 'all']:
                results['call_logs'] = [
                    log for log in self.get_call_logs()
                    if 'timestamp' in log and 
                    start <= datetime.strptime(log['timestamp'][:10], '%Y-%m-%d') <= end
                ]
            
            if data_type in ['messages', 'all']:
                results['messages'] = [
                    msg for msg in self.get_messages()
                    if 'timestamp' in msg and 
                    start <= datetime.strptime(msg['timestamp'][:10], '%Y-%m-%d') <= end
                ]
        
        except ValueError as e:
            print(f"Date parsing error: {e}")
            return {}
        
        return results
    
    def search_by_contact(self, contact_name: str = None, 
                         contact_number: str = None) -> Dict[str, List]:
        """
        Search for all data related to a specific contact.
        
        Args:
            contact_name: Name of the contact to search for
            contact_number: Phone number to search for
        
        Returns:
            Dictionary with related call logs and messages
        """
        results = {
            'call_logs': [],
            'messages': []
        }
        
        # Search call logs
        for log in self.get_call_logs():
            match = False
            if contact_name and 'contact_name' in log:
                if contact_name.lower() in log['contact_name'].lower():
                    match = True
            if contact_number and 'number' in log:
                if contact_number in log['number']:
                    match = True
            if match:
                results['call_logs'].append(log)
        
        # Search messages
        for msg in self.get_messages():
            match = False
            if contact_name and 'contact_name' in msg:
                if contact_name.lower() in msg['contact_name'].lower():
                    match = True
            if contact_number and 'number' in msg:
                if contact_number in msg['number']:
                    match = True
            if match:
                results['messages'].append(msg)
        
        return results
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get a complete summary of all data in the report.
        This is useful for the AI to understand what data is available.
        
        Returns:
            Dictionary with counts and basic info about all data types
        """
        summary = {
            'device_info': self.get_device_info(),
            'extraction_info': self.get_extraction_info(),
            'statistics': {
                'total_call_logs': len(self.get_call_logs()),
                'total_messages': len(self.get_messages()),
                'total_contacts': len(self.get_contacts()),
                'total_media': len(self.get_media()),
                'total_apps': len(self.get_apps()),
                'total_location_history': len(self.get_location_history()),
                'total_browser_history': len(self.get_browser_history()),
                'total_accounts': len(self.get_accounts()),
                'total_wifi_networks': len(self.get_wifi_networks()),
                'total_calendar_events': len(self.get_calendar_events()),
                'media_with_gps': len(self.get_locations_from_media())
            },
            'data_types_available': []
        }
        
        # List available data types
        if len(self.get_call_logs()) > 0:
            summary['data_types_available'].append('call_logs')
        if len(self.get_messages()) > 0:
            summary['data_types_available'].append('messages')
        if len(self.get_contacts()) > 0:
            summary['data_types_available'].append('contacts')
        if len(self.get_media()) > 0:
            summary['data_types_available'].append('media')
        if len(self.get_apps()) > 0:
            summary['data_types_available'].append('installed_apps')
        if len(self.get_location_history()) > 0:
            summary['data_types_available'].append('location_history')
        if len(self.get_browser_history()) > 0:
            summary['data_types_available'].append('browser_history')
        if len(self.get_accounts()) > 0:
            summary['data_types_available'].append('accounts')
        if len(self.get_wifi_networks()) > 0:
            summary['data_types_available'].append('wifi_networks')
        if len(self.get_calendar_events()) > 0:
            summary['data_types_available'].append('calendar_events')
        if len(self.get_locations_from_media()) > 0:
            summary['data_types_available'].append('gps_locations_from_media')
        
        return summary
    
    def format_for_llm(self) -> str:
        """
        Format the data in a way that's easy for the LLM to understand.
        This creates a text summary of all the data.
        
        Returns:
            Formatted string containing all data information
        """
        summary = self.get_summary()
        
        formatted = f"""
UFDR Report Summary:

Device Information:
- Manufacturer: {summary['device_info'].get('manufacturer', 'Unknown')}
- Model: {summary['device_info'].get('model', 'Unknown')}
- OS: {summary['device_info'].get('os', 'Unknown')}
- OS Version: {summary['device_info'].get('os_version', 'Unknown')}

Extraction Information:
- Date: {summary['extraction_info'].get('extraction_date', 'Unknown')}
- Tool: {summary['extraction_info'].get('tool_used', 'Unknown')}

Data Statistics:
- Total Call Logs: {summary['statistics']['total_call_logs']}
- Total Messages: {summary['statistics']['total_messages']}
- Total Contacts: {summary['statistics']['total_contacts']}
- Total Media Files: {summary['statistics']['total_media']}
- Total Installed Apps: {summary['statistics']['total_apps']}
- Total Location History: {summary['statistics']['total_location_history']}
- Total Browser History: {summary['statistics']['total_browser_history']}
- Total Accounts: {summary['statistics']['total_accounts']}
- Total WiFi Networks: {summary['statistics']['total_wifi_networks']}
- Total Calendar Events: {summary['statistics']['total_calendar_events']}
- Media Files with GPS: {summary['statistics']['media_with_gps']}

Available Data Types: {', '.join(summary['data_types_available'])}

Sample Data:
"""
        
        # Add sample call logs
        call_logs = self.get_call_logs()
        if call_logs:
            formatted += "\n--- Sample Call Logs (first 3) ---\n"
            for log in call_logs[:3]:
                formatted += f"- {log.get('type', 'N/A')} call with {log.get('contact_name', log.get('number', 'Unknown'))} on {log.get('timestamp', 'Unknown')}\n"
        
        # Add sample messages
        messages = self.get_messages()
        if messages:
            formatted += "\n--- Sample Messages (first 3) ---\n"
            for msg in messages[:3]:
                formatted += f"- {msg.get('app', 'SMS')} message from {msg.get('contact_name', msg.get('number', 'Unknown'))}: {msg.get('content', 'N/A')[:50]}...\n"
        
        # Add contacts
        contacts = self.get_contacts()
        if contacts:
            formatted += f"\n--- Total Contacts: {len(contacts)} ---\n"
            formatted += f"Sample: {', '.join([c.get('name', 'Unknown') for c in contacts[:5]])}\n"
        
        # Add location data
        location_history = self.get_location_history()
        if location_history:
            formatted += f"\n--- Location History: {len(location_history)} entries ---\n"
            for loc in location_history[:3]:
                formatted += f"- Location: {loc.get('location_name', 'Unknown')} at {loc.get('timestamp', 'Unknown')}\n"
        
        # Add GPS from media
        media_locations = self.get_locations_from_media()
        if media_locations:
            formatted += f"\n--- Media with GPS Data: {len(media_locations)} files ---\n"
            for item in media_locations[:3]:
                loc = item.get('location', {})
                formatted += f"- {item.get('filename', 'Unknown')}: {loc.get('location_name', f"Lat: {loc.get('latitude')}, Long: {loc.get('longitude')}")} at {item.get('timestamp', 'Unknown')}\n"
        
        # Add browser history
        browser_history = self.get_browser_history()
        if browser_history:
            formatted += f"\n--- Browser History: {len(browser_history)} entries ---\n"
        
        # Add accounts
        accounts = self.get_accounts()
        if accounts:
            formatted += f"\n--- User Accounts: {len(accounts)} accounts ---\n"
        
        # Add WiFi networks
        wifi = self.get_wifi_networks()
        if wifi:
            formatted += f"\n--- WiFi Networks: {len(wifi)} networks ---\n"
        
        # Add calendar events
        calendar = self.get_calendar_events()
        if calendar:
            formatted += f"\n--- Calendar Events: {len(calendar)} events ---\n"
        
        return formatted
