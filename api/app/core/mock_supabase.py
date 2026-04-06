"""
Mock Supabase client for local development/testing.
Stores data in-memory dictionaries. Replace with real Supabase client in production.
"""
from typing import Any, Dict, List, Optional
from datetime import datetime
import uuid


class MockTable:
    def __init__(self, db: dict, table_name: str):
        self.db = db
        self.table_name = table_name
        self._filters: List[dict] = []
        self._order_field: Optional[str] = None
        self._order_desc: bool = False

    def _ensure_table(self):
        if self.table_name not in self.db:
            self.db[self.table_name] = []

    def select(self, columns: str = "*"):
        self._select_columns = columns
        return self

    def insert(self, data: Any):
        self._ensure_table()
        if isinstance(data, list):
            for item in data:
                if "id" not in item:
                    item["id"] = str(uuid.uuid4())
                if "created_at" not in item:
                    item["created_at"] = datetime.utcnow().isoformat()
                if "updated_at" not in item:
                    item["updated_at"] = datetime.utcnow().isoformat()
                self.db[self.table_name].append(item)
            return MockResponse(data)
        else:
            if "id" not in data:
                data["id"] = str(uuid.uuid4())
            if "created_at" not in data:
                data["created_at"] = datetime.utcnow().isoformat()
            if "updated_at" not in data:
                data["updated_at"] = datetime.utcnow().isoformat()
            self.db[self.table_name].append(data)
            return MockResponse([data])

    def update(self, data: dict):
        self._update_data = data
        return self

    def delete(self):
        self._is_delete = True
        return self

    def eq(self, column: str, value: Any):
        self._filters.append({"type": "eq", "column": column, "value": value})
        return self

    def neq(self, column: str, value: Any):
        self._filters.append({"type": "neq", "column": column, "value": value})
        return self

    def gte(self, column: str, value: Any):
        self._filters.append({"type": "gte", "column": column, "value": value})
        return self

    def lte(self, column: str, value: Any):
        self._filters.append({"type": "lte", "column": column, "value": value})
        return self

    def order(self, column: str, desc: bool = False):
        self._order_field = column
        self._order_desc = desc
        return self

    def _matches_filters(self, item: dict) -> bool:
        for f in self._filters:
            col = f["column"]
            val = f["value"]
            # Handle nested column access (e.g. "events.date")
            if "." in col:
                parts = col.split(".")
                nested = item
                for p in parts:
                    nested = nested.get(p, {})
                item_val = nested
            else:
                item_val = item.get(col)

            if f["type"] == "eq" and item_val != val:
                return False
            elif f["type"] == "neq" and item_val == val:
                return False
            elif f["type"] == "gte" and (item_val is None or item_val < val):
                return False
            elif f["type"] == "lte" and (item_val is None or item_val > val):
                return False
        return True

    def execute(self):
        self._ensure_table()
        results = [item for item in self.db[self.table_name] if self._matches_filters(item)]

        if hasattr(self, "_is_delete"):
            deleted = [item for item in self.db[self.table_name] if self._matches_filters(item)]
            self.db[self.table_name] = [item for item in self.db[self.table_name] if not self._matches_filters(item)]
            self._filters.clear()
            return MockResponse(deleted)

        if hasattr(self, "_update_data"):
            for item in results:
                item.update(self._update_data)
                item["updated_at"] = datetime.utcnow().isoformat()
            self._filters.clear()
            return MockResponse(results)

        if self._order_field:
            results.sort(key=lambda x: x.get(self._order_field, ""), reverse=self._order_desc)

        self._filters.clear()
        return MockResponse(results)


class MockResponse:
    def __init__(self, data: List[dict]):
        self.data = data


class MockSupabase:
    def __init__(self):
        self.db: Dict[str, List[dict]] = {}

    def table(self, table_name: str) -> MockTable:
        return MockTable(self.db, table_name)


# Global mock instance
mock_supabase = MockSupabase()
