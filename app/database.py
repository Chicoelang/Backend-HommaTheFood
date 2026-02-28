"""
Database connection and initialization
"""
from supabase import create_client, Client
from app.config import settings

class SupabaseDB:
    """Supabase database client wrapper"""
    
    _client: Client = None
    
    @classmethod
    def get_client(cls) -> Client:
        """Get or create Supabase client instance"""
        if cls._client is None:
            if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
                raise ValueError("Supabase URL and KEY must be set in environment variables")
            
            cls._client = create_client(
                settings.SUPABASE_URL,
                settings.SUPABASE_KEY
            )
        return cls._client
    
    @classmethod
    def close(cls):
        """Close the Supabase client connection"""
        if cls._client:
            cls._client = None

# Create a function to get database instance
def get_db() -> Client:
    """Dependency function to get database client"""
    return SupabaseDB.get_client()
