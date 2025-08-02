#!/usr/bin/env python3
"""
Mystical Decode 409: Medieval Realms Terminal Gaming Environment
A feature-rich terminal gaming environment featuring expansive medieval worlds where 
players negotiate through challenging adaptive encounters, discovering empires via 
advanced emergent gameplay and artistic modern aesthetics.
"""

import random
import json
import os
import pickle
import importlib.util
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from datetime import datetime
from enum import Enum
import math

# === ENUMERATIONS ===

class ResourceType(Enum):
    GOLD = "gold"
    IRON = "iron"
    GRAIN = "grain"
    TIMBER = "timber"
    GEMS = "gems"
    MAGIC_CRYSTALS = "magic_crystals"
    SPICES = "spices"
    SILK = "silk"

class TerrainType(Enum):
    PLAINS = "plains"
    MOUNTAINS = "mountains"
    FORESTS = "forests"
    DESERTS = "deserts"
    SWAMPS = "swamps"
    OCEAN = "ocean"
    TUNDRA = "tundra"
    VOLCANIC = "volcanic"

class ClimateType(Enum):
    TEMPERATE = "temperate"
    ARCTIC = "arctic"
    TROPICAL = "tropical"
    CONTINENTAL = "continental"
    DESERT = "desert"
    MEDITERRANEAN = "mediterranean"

class EmpirePersonality(Enum):
    AGGRESSIVE = "aggressive"
    DIPLOMATIC = "diplomatic"
    ECONOMIC = "economic"
    EXPANSIONIST = "expansionist"
    MAGIC = "magic_oriented"
    ISOLATIONIST = "isolationist"

class UnitType(Enum):
    INFANTRY = "infantry"
    CAVALRY = "cavalry"
    ARCHERS = "archers"
    MAGES = "mages"
    SIEGE = "siege_weapons"

class SpellType(Enum):
    DAMAGE = "damage"
    HEALING = "healing"
    BUFF = "buff"
    DEBUFF = "debuff"
    SUMMON = "summon"

class WeatherType(Enum):
    CLEAR = "clear"
    RAIN = "rain"
    STORM = "storm"
    SNOW = "snow"
    FOG = "fog"
    HEAT_WAVE = "heat_wave"

class SeasonType(Enum):
    SPRING = "spring"
    SUMMER = "summer"
    AUTUMN = "autumn"
    WINTER = "winter"

# === DATA CLASSES ===

@dataclass
class Territory:
    id: str
    name: str
    resources: Dict[str, int]
    terrain: TerrainType
    climate: ClimateType
    strategic_value: int
    owner: Optional[str] = None
    population: int = 1000
    development_level: int = 1
    fortification_level: int = 0
    buildings: List[str] = field(default_factory=list)

@dataclass
class Unit:
    unit_type: UnitType
    count: int
    strength: int
    morale: int
    equipment_level: int

@dataclass
class Spell:
    name: str
    spell_type: SpellType
    mana_cost: int
    power: int
    description: str
    learned: bool = False

@dataclass
class Technology:
    name: str
    description: str
    cost: int
    prerequisites: List[str]
    researched: bool = False
    effects: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Quest:
    id: str
    title: str
    description: str
    objectives: List[str]
    rewards: Dict[str, Any]
    status: str  # 'available', 'active', 'completed', 'failed'
    quest_giver: str

@dataclass
class Event:
    id: str
    name: str
    description: str
    effects: Dict[str, Any]
    duration: int  # turns
    active: bool = True

@dataclass
class Achievement:
    id: str
    name: str
    description: str
    unlocked: bool = False
    unlock_conditions: Dict[str, Any] = field(default_factory=dict)

# === CORE CLASSES ===

class Empire:
    def __init__(self, name: str, personality: EmpirePersonality):
        self.name = name
        self.personality = personality
        self.resources = {
            "gold": 1000,
            "iron": 500,
            "grain": 750,
            "timber": 400,
            "gems": 200,
            "magic_crystals": 100
        }
        self.military_strength = 50
        self.diplomatic_relations = {}
        self.territories = []
        self.population = 10000
        self.technology_level = 1
        self.military_units = []
        self.active_events = []
        self.reputation = 50  # 0-100 scale
        
    def evaluate_proposal(self, proposal: Dict) -> Dict:
        """Advanced AI decision making based on empire personality"""
        base_acceptance = 0.5
        
        # Personality-based modifiers
        if self.personality == EmpirePersonality.AGGRESSIVE:
            base_acceptance += 0.2 if proposal.get('military_benefit', 0) > 0 else -0.3
        elif self.personality == EmpirePersonality.DIPLOMATIC:
            base_acceptance += 0.3 if proposal.get('diplomatic_benefit', 0) > 0 else -0.2
        elif self.personality == EmpirePersonality.ECONOMIC:
            base_acceptance += 0.4 if proposal.get('economic_benefit', 0) > 0 else -0.4
        elif self.personality == EmpirePersonality.EXPANSIONIST:
            base_acceptance += 0.25 if proposal.get('territory_gain', 0) > 0 else -0.2
        elif self.personality == EmpirePersonality.MAGIC:
            base_acceptance += 0.3 if proposal.get('magic_benefit', 0) > 0 else -0.25
        elif self.personality == EmpirePersonality.ISOLATIONIST:
            base_acceptance -= 0.3  # Generally less likely to accept
            
        # Resource-based modifiers
        if self.resources["gold"] < 200:
            base_acceptance += 0.1 if proposal.get('gold_gain', 0) > 0 else -0.1
            
        return {
            'accept': random.random() < base_acceptance,
            'counter_proposal': self._generate_counter_proposal(proposal) if base_acceptance < 0.7 else None
        }
    
    def _generate_counter_proposal(self, original: Dict) -> Dict:
        # AI generates counter offers based on needs
        gold_needed = self.resources["gold"] < 300
        territory_needed = len(self.territories) < 3
        
        return {
            'request': 'gold' if gold_needed else ('territory' if territory_needed else 'resources'),
            'offer': 'military_aid' if self.military_strength > 70 else 'trade_agreement'
        }
        
    def add_unit(self, unit_type: UnitType, count: int):
        """Add military units to the empire"""
        unit = Unit(
            unit_type=unit_type,
            count=count,
            strength=self._calculate_unit_strength(unit_type),
            morale=70,
            equipment_level=self.technology_level
        )
        self.military_units.append(unit)
        self.military_strength += unit.strength * count // 10
        
    def _calculate_unit_strength(self, unit_type: UnitType) -> int:
        base_strength = {
            UnitType.INFANTRY: 10,
            UnitType.CAVALRY: 15,
            UnitType.ARCHERS: 8,
            UnitType.MAGES: 20,
            UnitType.SIEGE: 25
        }
        return base_strength.get(unit_type, 10) * self.technology_level

class Character:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role  # 'ruler', 'general', 'merchant', 'mage', 'spy'
        self.level = 1
        self.experience = 0
        self.skills = {}
        self.achievements = []
        self.attributes = {
            'strength': 10,
            'intelligence': 10,
            'charisma': 10,
            'agility': 10
        }
        self.health = 100
        self.mana = 100 if role == 'mage' else 50
        self.inventory = []
        self.equipped_items = {}
        self.known_spells = []
        self.quests = []
        
    def gain_experience(self, amount: int):
        self.experience += amount
        if self.experience >= self.level * 100:
            self.level_up()
            
    def level_up(self):
        self.level += 1
        # Improve attributes based on role
        if self.role == 'ruler':
            self.attributes['charisma'] += 2
            self.attributes['intelligence'] += 1
        elif self.role == 'general':
            self.attributes['strength'] += 2
            self.attributes['agility'] += 1
        elif self.role == 'merchant':
            self.attributes['charisma'] += 2
            self.attributes['intelligence'] += 1
        elif self.role == 'mage':
            self.attributes['intelligence'] += 3
            self.mana += 20
        elif self.role == 'spy':
            self.attributes['agility'] += 2
            self.attributes['intelligence'] += 1
            
        self.health = 100 + (self.level * 10)
        print(f"Level up! {self.name} is now level {self.level}")
        
    def learn_spell(self, spell: Spell):
        if spell not in self.known_spells:
            self.known_spells.append(spell)
            spell.learned = True
            print(f"{self.name} learned {spell.name}!")
            
    def add_quest(self, quest: Quest):
        self.quests.append(quest)
        
    def complete_quest(self, quest_id: str):
        for quest in self.quests:
            if quest.id == quest_id and quest.status == 'active':
                quest.status = 'completed'
                return quest.rewards
        return None

class WorldGenerator:
    def __init__(self):
        self.terrains = list(TerrainType)
        self.resources = list(ResourceType)
        self.climate_zones = list(ClimateType)
        
    def generate_territory(self, territory_id: str) -> Territory:
        terrain = random.choice(self.terrains)
        climate = self._get_climate_for_terrain(terrain)
        
        # Generate resources based on terrain and climate
        resources = {}
        for resource in self.resources:
            # Base chance modified by terrain/climate
            base_chance = 0.3
            if self._resource_matches_terrain(resource, terrain):
                base_chance += 0.4
            if random.random() < base_chance:
                resources[resource.value] = random.randint(10, 100)
        
        return Territory(
            id=territory_id,
            name=self._generate_name(),
            resources=resources,
            terrain=terrain,
            climate=climate,
            strategic_value=random.randint(10, 100),
            population=random.randint(500, 5000)
        )
    
    def _get_climate_for_terrain(self, terrain: TerrainType) -> ClimateType:
        climate_mapping = {
            TerrainType.PLAINS: [ClimateType.TEMPERATE, ClimateType.CONTINENTAL],
            TerrainType.MOUNTAINS: [ClimateType.TEMPERATE, ClimateType.ARCTIC],
            TerrainType.FORESTS: [ClimateType.TEMPERATE, ClimateType.MEDITERRANEAN],
            TerrainType.DESERTS: [ClimateType.DESERT],
            TerrainType.SWAMPS: [ClimateType.TROPICAL],
            TerrainType.OCEAN: [ClimateType.MEDITERRANEAN],
            TerrainType.TUNDRA: [ClimateType.ARCTIC],
            TerrainType.VOLCANIC: [ClimateType.TROPICAL, ClimateType.DESERT]
        }
        return random.choice(climate_mapping.get(terrain, [ClimateType.TEMPERATE]))
    
    def _resource_matches_terrain(self, resource: ResourceType, terrain: TerrainType) -> bool:
        matches = {
            ResourceType.GOLD: [TerrainType.MOUNTAINS, TerrainType.SWAMPS],
            ResourceType.IRON: [TerrainType.MOUNTAINS, TerrainType.VOLCANIC],
            ResourceType.GRAIN: [TerrainType.PLAINS],
            ResourceType.TIMBER: [TerrainType.FORESTS],
            ResourceType.GEMS: [TerrainType.MOUNTAINS],
            ResourceType.MAGIC_CRYSTALS: [TerrainType.VOLCANIC, TerrainType.MOUNTAINS],
            ResourceType.SPICES: [TerrainType.DESERTS],  # Fixed: Changed from TROPICAL to DESERTS
            ResourceType.SILK: [TerrainType.FORESTS]
        }
        return terrain in matches.get(resource, [])
    
    def _generate_name(self) -> str:
        prefixes = ['North', 'South', 'East', 'West', 'High', 'Low', 'Great', 'Dark', 'Bright', 'Ancient']
        suffixes = ['Valley', 'Hills', 'Plains', 'Mountains', 'Lands', 'Shores', 'Forest', 'Marsh', 'Desert', 'Isles']
        descriptors = ['of the', 'beneath the', 'beyond the', 'across the']
        adjectives = ['Golden', 'Silver', 'Crimson', 'Azure', 'Emerald', 'Obsidian']
        
        # Different naming patterns
        pattern = random.choice([1, 2, 3])
        if pattern == 1:
            return f"{random.choice(prefixes)} {random.choice(suffixes)}"
        elif pattern == 2:
            return f"{random.choice(adjectives)} {random.choice(suffixes)}"
        else:
            return f"{random.choice(prefixes)} {random.choice(descriptors)} {random.choice(adjectives)} {random.choice(suffixes)}"

class NegotiationEngine:
    def __init__(self):
        self.proposal_types = [
            'trade_agreement',
            'military_alliance', 
            'resource_exchange',
            'territory_swap',
            'non_aggression_pact',
            'research_cooperation',
            'cultural_exchange'
        ]
        
    def initiate_negotiation(self, player_empire: Empire, ai_empire: Empire) -> Dict:
        return {
            'status': 'active',
            'player_empire': player_empire.name,
            'ai_empire': ai_empire.name,
            'round': 1,
            'proposals': [],
            'start_time': datetime.now()
        }
    
    def process_proposal(self, negotiation: Dict, proposal: Dict, proposer: str) -> Dict:
        # Evaluate proposal impact
        evaluation = self._evaluate_proposal_impact(proposal)
        negotiation['proposals'].append({
            'proposal': proposal,
            'evaluation': evaluation,
            'proposer': proposer,
            'time': datetime.now()
        })
        
        return evaluation
    
    def _evaluate_proposal_impact(self, proposal: Dict) -> Dict:
        impacts = {
            'economic_benefit': proposal.get('gold', 0) + proposal.get('resources_value', 0),
            'military_benefit': proposal.get('troops', 0) + proposal.get('alliance_strength', 0),
            'diplomatic_benefit': proposal.get('relations_boost', 0),
            'territory_gain': proposal.get('territory_value', 0),
            'knowledge_gain': proposal.get('research_points', 0)
        }
        
        total_benefit = sum(impacts.values())
        return {
            'impacts': impacts,
            'total_value': total_benefit,
            'risk_level': 'low' if total_benefit > 0 else 'high',
            'complexity': len([v for v in impacts.values() if v != 0])
        }

class CombatSystem:
    def __init__(self):
        self.battle_log = []
        
    def calculate_damage(self, attacker: Unit, defender: Unit) -> int:
        """Calculate damage based on unit stats and modifiers"""
        base_damage = attacker.strength * attacker.count // 10
        morale_modifier = attacker.morale / 100
        equipment_modifier = attacker.equipment_level / 10
        
        # Defender's defense reduces damage
        defense_reduction = min(0.5, defender.strength / 200)
        
        final_damage = base_damage * morale_modifier * equipment_modifier * (1 - defense_reduction)
        return max(1, int(final_damage))
        
    def simulate_battle(self, attacking_units: List[Unit], defending_units: List[Unit]) -> Dict:
        """Simulate a turn-based battle"""
        battle_result = {
            'attacker_losses': 0,
            'defender_losses': 0,
            'victor': None,
            'turns': 0,
            'log': []
        }
        
        # Make copies to avoid modifying originals
        attacker_copy = [Unit(u.unit_type, u.count, u.strength, u.morale, u.equipment_level) for u in attacking_units]
        defender_copy = [Unit(u.unit_type, u.count, u.strength, u.morale, u.equipment_level) for u in defending_units]
        
        turn = 0
        max_turns = 20  # Prevent infinite battles
        
        while turn < max_turns:
            turn += 1
            battle_result['turns'] = turn
            
            # Attacker phase
            if attacker_copy and defender_copy:
                attacker_unit = random.choice(attacker_copy)
                defender_unit = random.choice(defender_copy)
                damage = self.calculate_damage(attacker_unit, defender_unit)
                
                # Apply damage
                defender_unit.count -= max(1, damage // defender_unit.strength)
                if defender_unit.count <= 0:
                    defender_copy.remove(defender_unit)
                    battle_result['defender_losses'] += 1
                    
                battle_result['log'].append(f"Turn {turn}: {attacker_unit.unit_type.value} attacks {defender_unit.unit_type.value} for {damage} damage")
            
            # Defender phase
            if defender_copy and attacker_copy:
                defender_unit = random.choice(defender_copy)
                attacker_unit = random.choice(attacker_copy)
                damage = self.calculate_damage(defender_unit, attacker_unit)
                
                # Apply damage
                attacker_unit.count -= max(1, damage // attacker_unit.strength)
                if attacker_unit.count <= 0:
                    attacker_copy.remove(attacker_unit)
                    battle_result['attacker_losses'] += 1
                    
                battle_result['log'].append(f"Turn {turn}: {defender_unit.unit_type.value} attacks {attacker_unit.unit_type.value} for {damage} damage")
            
            # Check for victory
            if not attacker_copy:
                battle_result['victor'] = 'defender'
                break
            elif not defender_copy:
                battle_result['victor'] = 'attacker'
                break
                
        if battle_result['victor'] is None:
            battle_result['victor'] = 'draw'  # Draw after max turns
            
        return battle_result

class MagicSystem:
    def __init__(self):
        self.spells = self._initialize_spells()
        
    def _initialize_spells(self) -> List[Spell]:
        return [
            Spell("Fireball", SpellType.DAMAGE, 15, 25, "Launches a ball of fire at enemies"),
            Spell("Heal", SpellType.HEALING, 10, 20, "Restores health to allies"),
            Spell("Shield", SpellType.BUFF, 12, 15, "Creates a protective barrier"),
            Spell("Weaken", SpellType.DEBUFF, 8, 10, "Reduces enemy strength"),
            Spell("Summon Wolf", SpellType.SUMMON, 20, 1, "Summons a wolf companion"),
            Spell("Lightning Bolt", SpellType.DAMAGE, 18, 30, "Strikes enemies with lightning"),
            Spell("Regeneration", SpellType.HEALING, 25, 35, "Gradually restores health over time"),
            Spell("Invisibility", SpellType.BUFF, 30, 20, "Makes caster invisible to enemies")
        ]
        
    def get_spell_by_name(self, name: str) -> Optional[Spell]:
        for spell in self.spells:
            if spell.name.lower() == name.lower():
                return spell
        return None
        
    def cast_spell(self, caster: Character, spell: Spell, target=None) -> Dict:
        """Cast a spell and return results"""
        if not spell.learned:
            return {"success": False, "message": f"{caster.name} hasn't learned {spell.name}"}
            
        if caster.mana < spell.mana_cost:
            return {"success": False, "message": f"Not enough mana to cast {spell.name}"}
            
        caster.mana -= spell.mana_cost
        
        result = {
            "success": True,
            "spell": spell.name,
            "mana_cost": spell.mana_cost,
            "effect": spell.spell_type.value
        }
        
        if spell.spell_type == SpellType.DAMAGE:
            result["damage"] = spell.power
        elif spell.spell_type == SpellType.HEALING:
            result["healing"] = spell.power
        elif spell.spell_type == SpellType.BUFF:
            result["buff_amount"] = spell.power
        elif spell.spell_type == SpellType.DEBUFF:
            result["debuff_amount"] = spell.power
            
        return result

class TechnologyTree:
    def __init__(self):
        self.technologies = self._initialize_technologies()
        
    def _initialize_technologies(self) -> List[Technology]:
        return [
            Technology("Agriculture", "Basic farming techniques", 100, [], 
                      effects={"food_production": 1.2}),
            Technology("Metallurgy", "Advanced metalworking", 150, ["Agriculture"],
                      effects={"weapon_strength": 1.3}),
            Technology("Architecture", "Improved building techniques", 200, ["Agriculture"],
                      effects={"building_efficiency": 1.25}),
            Technology("Military Tactics", "Advanced battlefield strategies", 180, ["Metallurgy"],
                      effects={"unit_effectiveness": 1.2}),
            Technology("Magic Theory", "Understanding of arcane forces", 250, ["Agriculture"],
                      effects={"mana_regeneration": 1.5}),
            Technology("Trade Routes", "Establishment of commerce networks", 175, ["Architecture"],
                      effects={"trade_income": 1.4}),
            Technology("Siege Engineering", "Construction of siege weapons", 220, ["Military Tactics", "Metallurgy"],
                      effects={"siege_capability": 1.0}),
            Technology("Enchantment", "Infusing magic into items", 300, ["Magic Theory", "Metallurgy"],
                      effects={"magic_item_creation": True})
        ]
        
    def can_research(self, tech: Technology, player_techs: List[str]) -> bool:
        """Check if player can research this technology"""
        return all(prereq in player_techs for prereq in tech.prerequisites)
        
    def research_technology(self, tech: Technology, empire: Empire) -> bool:
        """Attempt to research a technology"""
        if empire.resources["gold"] >= tech.cost:
            empire.resources["gold"] -= tech.cost
            tech.researched = True
            empire.technology_level += 1
            
            # Apply effects
            for effect, value in tech.effects.items():
                if effect == "weapon_strength":
                    # Increase military strength
                    empire.military_strength = int(empire.military_strength * value)
                elif effect == "trade_income":
                    # Increase gold income
                    empire.resources["gold"] += int(100 * (value - 1))
                    
            return True
        return False

class QuestSystem:
    def __init__(self):
        self.quests = self._initialize_quests()
        
    def _initialize_quests(self) -> List[Quest]:
        return [
            Quest("q001", "Bandit Trouble", "Clear out bandits from the northern roads", 
                  ["Eliminate 10 bandits", "Report to the sheriff"], 
                  {"gold": 200, "experience": 150}, "available", "Sheriff"),
            Quest("q002", "Lost Caravan", "Find the missing merchant caravan", 
                  ["Locate caravan", "Escort to safety"], 
                  {"gold": 300, "resources": {"spices": 50}}, "available", "Merchant Guild"),
            Quest("q003", "Ancient Ruins", "Explore the mysterious ancient ruins", 
                  ["Map the ruins", "Retrieve artifact"], 
                  {"magic_item": "Ancient Amulet", "experience": 250}, "available", "Scholar"),
            Quest("q004", "Diplomatic Mission", "Negotiate peace between two feuding lords", 
                  ["Meet with Lord A", "Meet with Lord B", "Broker agreement"], 
                  {"diplomatic_points": 20, "gold": 150}, "available", "King"),
            Quest("q005", "Magical Disturbance", "Investigate strange magical readings", 
                  ["Locate source", "Contain magical energy"], 
                  {"spell": "Detect Magic", "magic_crystals": 25}, "available", "Court Mage")
        ]
        
    def get_available_quests(self) -> List[Quest]:
        return [q for q in self.quests if q.status == "available"]
        
    def accept_quest(self, quest_id: str, character: Character) -> bool:
        for quest in self.quests:
            if quest.id == quest_id and quest.status == "available":
                quest.status = "active"
                character.add_quest(quest)
                return True
        return False

class EventSystem:
    def __init__(self):
        self.events = self._initialize_events()
        
    def _initialize_events(self) -> List[Event]:
        return [
            Event("ev001", "Bountiful Harvest", "Exceptional weather leads to increased food production",
                  {"resources": {"grain": 200}}, 3),
            Event("ev002", "Plague Outbreak", "Disease spreads through the population",
                  {"population": -0.2, "resources": {"grain": -100}}, 5),
            Event("ev003", "Trade Boom", "New trade routes increase wealth",
                  {"resources": {"gold": 300}}, 4),
            Event("ev004", "Natural Disaster", "Earthquake damages infrastructure",
                  {"development": -1, "population": -0.1}, 2),
            Event("ev005", "Magical Convergence", "Arcane energies enhance magical abilities",
                  {"mana_regeneration": 1.5, "magic_research": 1.3}, 3)
        ]
        
    def trigger_random_event(self, empire: Empire) -> Optional[Event]:
        """Randomly trigger an event that affects the empire"""
        if random.random() < 0.15:  # 15% chance per turn
            event = random.choice(self.events)
            self._apply_event_effects(event, empire)
            empire.active_events.append(event)
            return event
        return None
        
    def _apply_event_effects(self, event: Event, empire: Empire):
        """Apply event effects to empire"""
        for effect_type, value in event.effects.items():
            if effect_type == "resources":
                for resource, amount in value.items():
                    if resource in empire.resources:
                        empire.resources[resource] = max(0, empire.resources[resource] + amount)
            elif effect_type == "population":
                empire.population = int(empire.population * (1 + value))
            elif effect_type == "development":
                # Apply to territories
                for territory in empire.territories[:3]:  # First 3 territories
                    territory.development_level = max(1, territory.development_level + int(value))

class WeatherSystem:
    def __init__(self):
        self.current_weather = WeatherType.CLEAR
        self.current_season = SeasonType.SPRING
        self.turn_count = 0
        
    def update_weather(self) -> Tuple[WeatherType, SeasonType]:
        """Update weather and season based on turn count"""
        self.turn_count += 1
        
        # Change season every 50 turns
        season_index = (self.turn_count // 50) % 4
        season_mapping = [SeasonType.SPRING, SeasonType.SUMMER, SeasonType.AUTUMN, SeasonType.WINTER]
        self.current_season = season_mapping[season_index]
        
        # Weather changes based on season
        season_weather_weights = {
            SeasonType.SPRING: {WeatherType.CLEAR: 0.4, WeatherType.RAIN: 0.3, WeatherType.STORM: 0.1, WeatherType.FOG: 0.2},
            SeasonType.SUMMER: {WeatherType.CLEAR: 0.5, WeatherType.HEAT_WAVE: 0.2, WeatherType.STORM: 0.15, WeatherType.FOG: 0.15},
            SeasonType.AUTUMN: {WeatherType.CLEAR: 0.3, WeatherType.RAIN: 0.4, WeatherType.STORM: 0.2, WeatherType.FOG: 0.1},
            SeasonType.WINTER: {WeatherType.CLEAR: 0.2, WeatherType.SNOW: 0.5, WeatherType.STORM: 0.2, WeatherType.FOG: 0.1}
        }
        
        weights = season_weather_weights[self.current_season]
        weather_types = list(weights.keys())
        probabilities = list(weights.values())
        
        # Normalize probabilities
        total = sum(probabilities)
        if total > 0:
            probabilities = [p/total for p in probabilities]
        else:
            probabilities = [1.0/len(probabilities)] * len(probabilities)
        
        self.current_weather = random.choices(weather_types, probabilities)[0]
        return self.current_weather, self.current_season
        
    def get_weather_effects(self) -> Dict[str, float]:
        """Get effects of current weather"""
        effects = {}
        if self.current_weather == WeatherType.RAIN:
            effects["movement_speed"] = 0.8
            effects["agriculture"] = 1.2
        elif self.current_weather == WeatherType.STORM:
            effects["movement_speed"] = 0.5
            effects["naval_travel"] = 0.3
            effects["siege_effectiveness"] = 0.7
        elif self.current_weather == WeatherType.SNOW:
            effects["movement_speed"] = 0.6
            effects["agriculture"] = 0.5
        elif self.current_weather == WeatherType.HEAT_WAVE:
            effects["agriculture"] = 0.7
            effects["population_health"] = 0.9
        elif self.current_weather == WeatherType.FOG:
            effects["visibility"] = 0.4
            effects["archer_effectiveness"] = 0.6
            
        return effects

class VisualEngine:
    def __init__(self):
        self.colors = {
            'empire': '\033[94m',      # Blue
            'territory': '\033[92m',   # Green
            'resource': '\033[93m',    # Yellow
            'warning': '\033[91m',     # Red
            'success': '\033[92m',     # Green
            'info': '\033[96m',        # Cyan
            'magic': '\033[95m',       # Magenta
            'combat': '\033[91m',      # Red
            'diplomacy': '\033[94m',   # Blue
            'technology': '\033[93m',  # Yellow
            'quest': '\033[96m',       # Cyan
            'event': '\033[95m',       # Magenta
            'reset': '\033[0m'
        }
        
    def render_world_map(self, territories: List[Territory], player_empire: Empire = None) -> str:
        map_display = f"{self.colors['info']}=== MEDIEVAL REALMS WORLD MAP ==={self.colors['reset']}\n"
        
        # Group territories by terrain for better visualization
        terrain_groups = {}
        for territory in territories[:30]:  # Show first 30 territories
            if territory.terrain not in terrain_groups:
                terrain_groups[territory.terrain] = []
            terrain_groups[territory.terrain].append(territory)
            
        for terrain, terr_list in terrain_groups.items():
            terrain_color = self._get_terrain_color(terrain)
            map_display += f"\n{terrain_color}{terrain.value.upper()}{self.colors['reset']} territories:\n"
            for i, territory in enumerate(terr_list[:5]):  # Show up to 5 per terrain
                owner_info = f" [{territory.owner}]" if territory.owner else ""
                map_display += f"  {self.colors['territory']}{territory.name}{self.colors['reset']}{owner_info}"
                if territory.resources:
                    res_display = ", ".join([f"{k}:{v}" for k, v in list(territory.resources.items())[:2]])
                    map_display += f" ({res_display})"
                map_display += "\n"
                
        return map_display
    
    def _get_terrain_color(self, terrain: TerrainType) -> str:
        color_map = {
            TerrainType.PLAINS: '\033[92m',
            TerrainType.MOUNTAINS: '\033[90m',
            TerrainType.FORESTS: '\033[32m',
            TerrainType.DESERTS: '\033[33m',
            TerrainType.SWAMPS: '\033[36m',
            TerrainType.OCEAN: '\033[34m',
            TerrainType.TUNDRA: '\033[37m',
            TerrainType.VOLCANIC: '\033[31m'
        }
        return color_map.get(terrain, self.colors['territory'])
    
    def render_empire_status(self, empire: Empire) -> str:
        status = f"\n{self.colors['empire']}=== {empire.name} EMPIRE STATUS ==={self.colors['reset']}\n"
        status += f"Ruler: {empire.name}\n"
        status += f"Population: {empire.population:,}\n"
        status += f"Military Strength: {empire.military_strength}\n"
        status += f"Technology Level: {empire.technology_level}\n"
        status += f"Reputation: {empire.reputation}/100\n"
        status += f"Territories: {len(empire.territories)}\n\n"
        
        status += f"{self.colors['resource']}Resources:{self.colors['reset']}\n"
        for resource, amount in empire.resources.items():
            status += f"  {resource.replace('_', ' ').title()}: {amount}\n"
            
        if empire.military_units:
            status += f"\n{self.colors['combat']}Military Units:{self.colors['reset']}\n"
            for unit in empire.military_units[:5]:  # Show first 5
                status += f"  {unit.unit_type.value.title()}: {unit.count} (Str: {unit.strength})\n"
            if len(empire.military_units) > 5:
                status += f"  ... and {len(empire.military_units) - 5} more unit types\n"
                
        if empire.active_events:
            status += f"\n{self.colors['event']}Active Events:{self.colors['reset']}\n"
            for event in empire.active_events[:3]:
                status += f"  {event.name}\n"
                
        return status
    
    def render_character_sheet(self, character: Character) -> str:
        sheet = f"\n{self.colors['info']}=== CHARACTER SHEET ==={self.colors['reset']}\n"
        sheet += f"Name: {character.name}\n"
        sheet += f"Role: {character.role.title()}\n"
        sheet += f"Level: {character.level}\n"
        sheet += f"Experience: {character.experience}/{character.level * 100}\n"
        sheet += f"Health: {character.health}/100\n"
        sheet += f"Mana: {character.mana}\n\n"
        
        sheet += f"{self.colors['info']}Attributes:{self.colors['reset']}\n"
        for attr, value in character.attributes.items():
            sheet += f"  {attr.title()}: {value}\n"
            
        if character.known_spells:
            sheet += f"\n{self.colors['magic']}Known Spells:{self.colors['reset']}\n"
            for spell in character.known_spells[:5]:
                sheet += f"  {spell.name} ({spell.spell_type.value})\n"
            if len(character.known_spells) > 5:
                sheet += f"  ... and {len(character.known_spells) - 5} more spells\n"
                
        if character.quests:
            sheet += f"\n{self.colors['quest']}Active Quests:{self.colors['reset']}\n"
            for quest in [q for q in character.quests if q.status == 'active'][:3]:
                sheet += f"  {quest.title}\n"
                
        return sheet

class SaveManager:
    def __init__(self, save_directory: str = "saves"):
        self.save_directory = save_directory
        os.makedirs(save_directory, exist_ok=True)
        
    def save_game(self, game_state: Dict, profile_name: str = "default") -> str:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{profile_name}_{timestamp}.sav"
        filepath = os.path.join(self.save_directory, filename)
        
        save_data = {
            'timestamp': timestamp,
            'profile': profile_name,
            'game_state': game_state,
            'version': '2.0'
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(save_data, f)
            
        return filepath
    
    def load_game(self, filepath: str) -> Dict:
        with open(filepath, 'rb') as f:
            return pickle.load(f)
    
    def list_saves(self) -> List[str]:
        return [f for f in os.listdir(self.save_directory) if f.endswith('.sav')]

class ModManager:
    def __init__(self, mods_directory: str = "mods"):
        self.mods_directory = mods_directory
        self.active_mods = []
        os.makedirs(mods_directory, exist_ok=True)
        
    def load_mod(self, mod_name: str):
        mod_path = os.path.join(self.mods_directory, mod_name, 'mod.py')
        if os.path.exists(mod_path):
            # Dynamic import of mod
            spec = importlib.util.spec_from_file_location(mod_name, mod_path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            self.active_mods.append(mod)
            return True
        return False
    
    def apply_mod_hooks(self, game_engine):
        """Apply mod modifications to game engine"""
        for mod in self.active_mods:
            if hasattr(mod, 'modify_game'):
                mod.modify_game(game_engine)

class TournamentManager:
    def __init__(self):
        self.tournaments = []
        
    def create_tournament(self, name: str, participants: List[Empire]) -> Dict:
        tournament = {
            'id': f"tourn_{len(self.tournaments)}",
            'name': name,
            'participants': participants,
            'rounds': [],
            'matches': [],
            'status': 'pending',
            'winner': None,
            'created': datetime.now()
        }
        self.tournaments.append(tournament)
        return tournament
        
    def run_tournament_round(self, tournament: Dict) -> Dict:
        # Simple round-robin for now
        if len(tournament['participants']) < 2:
            return {"error": "Not enough participants"}
            
        matches = []
        participants = tournament['participants']
        
        # Create matches
        for i in range(len(participants)):
            for j in range(i+1, len(participants)):
                match = {
                    'id': f"match_{len(tournament['matches'])}",
                    'participants': [participants[i], participants[j]],
                    'winner': None,
                    'status': 'pending'
                }
                matches.append(match)
                tournament['matches'].append(match)
                
        tournament['rounds'].append({
            'round_number': len(tournament['rounds']) + 1,
            'matches': matches,
            'status': 'completed'
        })
        
        return {"matches_created": len(matches)}

class AchievementSystem:
    def __init__(self):
        self.achievements = self._initialize_achievements()
        
    def _initialize_achievements(self) -> List[Achievement]:
        return [
            Achievement("ach001", "First Blood", "Win your first battle",
                       unlock_conditions={"battles_won": 1}),
            Achievement("ach002", "Diplomat", "Complete 5 diplomatic negotiations",
                       unlock_conditions={"negotiations_completed": 5}),
            Achievement("ach003", "Builder", "Develop 10 territories",
                       unlock_conditions={"territories_developed": 10}),
            Achievement("ach004", "Scholar", "Research 5 technologies",
                       unlock_conditions={"technologies_researched": 5}),
            Achievement("ach005", "Explorer", "Discover 20 territories",
                       unlock_conditions={"territories_discovered": 20}),
            Achievement("ach006", "Mage Apprentice", "Learn 3 spells",
                       unlock_conditions={"spells_learned": 3}),
            Achievement("ach007", "Quest Master", "Complete 10 quests",
                       unlock_conditions={"quests_completed": 10}),
            Achievement("ach008", "Trader", "Accumulate 5000 gold",
                       unlock_conditions={"gold_accumulated": 5000})
        ]
        
    def check_achievements(self, player_stats: Dict) -> List[Achievement]:
        """Check which achievements have been unlocked"""
        unlocked = []
        for achievement in self.achievements:
            if not achievement.unlocked:
                # Check if conditions are met
                conditions_met = True
                for condition, value in achievement.unlock_conditions.items():
                    if player_stats.get(condition, 0) < value:
                        conditions_met = False
                        break
                        
                if conditions_met:
                    achievement.unlocked = True
                    unlocked.append(achievement)
                    
        return unlocked

# === MAIN GAME CLASS ===

class MedievalRealmsGame:
    def __init__(self):
        self.world_gen = WorldGenerator()
        self.visual_engine = VisualEngine()
        self.negotiation_engine = NegotiationEngine()
        self.combat_system = CombatSystem()
        self.magic_system = MagicSystem()
        self.tech_tree = TechnologyTree()
        self.quest_system = QuestSystem()
        self.event_system = EventSystem()
        self.weather_system = WeatherSystem()
        self.save_manager = SaveManager()
        self.mod_manager = ModManager()
        self.tournament_manager = TournamentManager()
        self.achievement_system = AchievementSystem()
        
        # Game state
        self.turn_count = 0
        self.game_speed = 1  # Turns per action
        
        # Initialize game world
        self.territories = [self.world_gen.generate_territory(f"terr_{i}") for i in range(100)]
        self.player_empire = Empire("Your Kingdom", EmpirePersonality.DIPLOMATIC)
        self.player_character = Character("Player Ruler", "ruler")
        
        # Assign some territories to player
        for i in range(5):
            if i < len(self.territories):
                self.territories[i].owner = self.player_empire.name
                self.player_empire.territories.append(self.territories[i])
                
        self.ai_empires = [
            Empire("Kingdom of Valdris", EmpirePersonality.DIPLOMATIC),
            Empire("Ironhold Clans", EmpirePersonality.AGGRESSIVE),
            Empire("Merchant Republic of Theris", EmpirePersonality.ECONOMIC),
            Empire("Desert Empire of Kharis", EmpirePersonality.EXPANSIONIST),
            Empire("Arcane Dominion", EmpirePersonality.MAGIC),
            Empire("Isolated Monastery", EmpirePersonality.ISOLATIONIST)
        ]
        self.all_empires = [self.player_empire] + self.ai_empires
        
        # Player stats for achievements
        self.player_stats = {
            "battles_won": 0,
            "negotiations_completed": 0,
            "territories_developed": 0,
            "technologies_researched": 0,
            "territories_discovered": 0,
            "spells_learned": 0,
            "quests_completed": 0,
            "gold_accumulated": 1000
        }
        
        # Initialize some starting units
        self.player_empire.add_unit(UnitType.INFANTRY, 100)
        self.player_empire.add_unit(UnitType.ARCHERS, 50)
        
    def start_game(self):
        print(self.visual_engine.render_world_map(self.territories, self.player_empire))
        print(f"\n{self.visual_engine.colors['info']}Welcome to Mystical Decode 409: Medieval Realms!{self.visual_engine.colors['reset']}")
        print("Navigate medieval realms, negotiate with empires, and build your dynasty.")
        print(f"Current Season: {self.weather_system.current_season.value.title()}")
        print(f"Current Weather: {self.weather_system.current_weather.value.replace('_', ' ').title()}")
        
        while True:
            self.main_menu()
            
    def main_menu(self):
        print(f"\n{self.visual_engine.colors['info']}=== MAIN MENU ==={self.visual_engine.colors['reset']}")
        print("1. Explore World")
        print("2. Manage Empire")
        print("3. Character Management")
        print("4. Diplomacy & Negotiation")
        print("5. Military & Combat")
        print("6. Magic & Spells")
        print("7. Technology & Research")
        print("8. Quests & Adventures")
        print("9. Events & Weather")
        print("10. Tournaments")
        print("11. Achievements")
        print("12. Save Game")
        print("13. Load Game")
        print("14. Mod Management")
        print("15. Next Turn")
        print("16. Exit")
        
        choice = input("Select option: ")
        
        menu_actions = {
            "1": self.explore_world,
            "2": self.manage_empire,
            "3": self.character_management,
            "4": self.diplomacy_menu,
            "5": self.military_menu,
            "6": self.magic_menu,
            "7": self.technology_menu,
            "8": self.quests_menu,
            "9": self.events_menu,
            "10": self.tournaments_menu,
            "11": self.achievements_menu,
            "12": self.save_game,
            "13": self.load_game,
            "14": self.mod_management,
            "15": self.next_turn,
            "16": self.exit_game
        }
        
        if choice in menu_actions:
            menu_actions[choice]()
        else:
            print(f"{self.visual_engine.colors['warning']}Invalid option. Please try again.{self.visual_engine.colors['reset']}")
            
    def next_turn(self):
        """Advance the game by one turn"""
        self.turn_count += 1
        
        # Update weather and season
        weather, season = self.weather_system.update_weather()
        
        # Trigger random events
        event = self.event_system.trigger_random_event(self.player_empire)
        if event:
            print(f"{self.visual_engine.colors['event']}Event: {event.name}{self.visual_engine.colors['reset']}")
            print(f"Description: {event.description}")
            
        # Resource generation
        self._generate_resources()
        
        # Update empire stats
        self._update_empire_stats()
        
        print(f"\n{self.visual_engine.colors['info']}=== TURN {self.turn_count} ==={self.visual_engine.colors['reset']}")
        print(f"Season: {season.value.title()}, Weather: {weather.value.replace('_', ' ').title()}")
        print("Turn completed. Resources generated and events processed.")
        
    def _generate_resources(self):
        """Generate resources based on territories and current conditions"""
        for territory in self.player_empire.territories:
            # Base resource generation
            for resource, amount in territory.resources.items():
                if resource in self.player_empire.resources:
                    # Weather effects
                    weather_effects = self.weather_system.get_weather_effects()
                    multiplier = weather_effects.get("agriculture", 1.0) if "grain" in resource else 1.0
                    multiplier = weather_effects.get("agriculture", 1.0) if "timber" in resource else multiplier
                    
                    # Development bonus
                    dev_bonus = 1.0 + (territory.development_level * 0.1)
                    
                    generated = int(amount * multiplier * dev_bonus)
                    self.player_empire.resources[resource] += generated
                    
                    # Update player stats for achievements
                    if resource == "gold":
                        self.player_stats["gold_accumulated"] += generated
                        
    def _update_empire_stats(self):
        """Update empire statistics"""
        # Population growth
        growth_rate = 0.02  # 2% per turn
        self.player_empire.population = int(self.player_empire.population * (1 + growth_rate))
        
        # Military maintenance
        maintenance_cost = sum(unit.count * 2 for unit in self.player_empire.military_units)
        self.player_empire.resources["gold"] = max(0, 
            self.player_empire.resources["gold"] - maintenance_cost)
            
    def explore_world(self):
        print(self.visual_engine.render_world_map(self.territories, self.player_empire))
        print(f"\n{self.visual_engine.colors['info']}World Exploration:{self.visual_engine.colors['reset']}")
        print(f"Total Territories: {len(self.territories)}")
        print(f"Controlled Territories: {len(self.player_empire.territories)}")
        print(f"Unique Terrains: {len(set(t.terrain for t in self.territories))}")
        print(f"Resource Types: {len(list(ResourceType))}")
        
        # Detailed territory view
        print(f"\n{self.visual_engine.colors['territory']}Your Territories:{self.visual_engine.colors['reset']}")
        for i, territory in enumerate(self.player_empire.territories[:10]):
            print(f"  {i+1}. {territory.name}")
            print(f"     Terrain: {territory.terrain.value}, Climate: {territory.climate.value}")
            print(f"     Population: {territory.population:,}, Development: {territory.development_level}")
            if territory.resources:
                res_display = ", ".join([f"{k}:{v}" for k, v in list(territory.resources.items())[:3]])
                print(f"     Resources: {res_display}")
            print()
            
        if len(self.player_empire.territories) > 10:
            print(f"  ... and {len(self.player_empire.territories) - 10} more territories")
            
    def manage_empire(self):
        while True:
            print(f"\n{self.visual_engine.colors['empire']}=== EMPIRE MANAGEMENT ==={self.visual_engine.colors['reset']}")
            print("1. View Empire Status")
            print("2. Develop Territory")
            print("3. Manage Resources")
            print("4. Build Infrastructure")
            print("5. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                print(self.visual_engine.render_empire_status(self.player_empire))
            elif choice == "2":
                self.develop_territory()
            elif choice == "3":
                self.manage_resources()
            elif choice == "4":
                self.build_infrastructure()
            elif choice == "5":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def develop_territory(self):
        if not self.player_empire.territories:
            print(f"{self.visual_engine.colors['warning']}You don't control any territories.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select territory to develop:{self.visual_engine.colors['reset']}")
        for i, territory in enumerate(self.player_empire.territories):
            print(f"{i+1}. {territory.name} (Level {territory.development_level})")
            
        try:
            choice = int(input("Select territory: ")) - 1
            if 0 <= choice < len(self.player_empire.territories):
                territory = self.player_empire.territories[choice]
                
                # Development cost
                cost = territory.development_level * 200
                if self.player_empire.resources["gold"] >= cost:
                    self.player_empire.resources["gold"] -= cost
                    territory.development_level += 1
                    self.player_stats["territories_developed"] += 1
                    print(f"{self.visual_engine.colors['success']}{territory.name} developed to level {territory.development_level}!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough gold. Need {cost} gold.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def manage_resources(self):
        print(f"\n{self.visual_engine.colors['resource']}Resource Management:{self.visual_engine.colors['reset']}")
        print("Current Resources:")
        for resource, amount in self.player_empire.resources.items():
            print(f"  {resource.replace('_', ' ').title()}: {amount}")
            
        print("\nResource Actions:")
        print("1. Trade Resources")
        print("2. Convert Resources")
        print("3. Back")
        
        choice = input("Select option: ")
        if choice == "1":
            self.trade_resources()
        elif choice == "2":
            self.convert_resources()
            
    def trade_resources(self):
        print(f"\n{self.visual_engine.colors['info']}Available for Trade:{self.visual_engine.colors['reset']}")
        tradeable = [(k, v) for k, v in self.player_empire.resources.items() if v > 100]
        if not tradeable:
            print("Not enough resources to trade.")
            return
            
        for i, (resource, amount) in enumerate(tradeable):
            print(f"{i+1}. {resource.replace('_', ' ').title()}: {amount}")
            
        try:
            choice = int(input("Select resource to trade: ")) - 1
            if 0 <= choice < len(tradeable):
                resource, amount = tradeable[choice]
                trade_amount = min(amount, int(input(f"Amount to trade (max {amount}): ") or 0))
                if trade_amount > 0:
                    # Simple trade ratio
                    gold_gained = trade_amount // 2
                    self.player_empire.resources[resource] -= trade_amount
                    self.player_empire.resources["gold"] += gold_gained
                    print(f"{self.visual_engine.colors['success']}Traded {trade_amount} {resource} for {gold_gained} gold!{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter valid numbers.{self.visual_engine.colors['reset']}")
            
    def convert_resources(self):
        print(f"\n{self.visual_engine.colors['info']}Resource Conversion:{self.visual_engine.colors['reset']}")
        print("Conversion options:")
        print("1. Timber + Iron -> Siege Weapons (100 timber + 50 iron = 10 siege)")
        print("2. Grain + Gold -> Population Growth (200 grain + 100 gold = +100 population)")
        
        choice = input("Select conversion: ")
        if choice == "1":
            timber = self.player_empire.resources["timber"]
            iron = self.player_empire.resources["iron"]
            if timber >= 100 and iron >= 50:
                self.player_empire.resources["timber"] -= 100
                self.player_empire.resources["iron"] -= 50
                self.player_empire.add_unit(UnitType.SIEGE, 10)
                print(f"{self.visual_engine.colors['success']}Converted resources to 10 Siege Weapons!{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough resources for conversion.{self.visual_engine.colors['reset']}")
        elif choice == "2":
            grain = self.player_empire.resources["grain"]
            gold = self.player_empire.resources["gold"]
            if grain >= 200 and gold >= 100:
                self.player_empire.resources["grain"] -= 200
                self.player_empire.resources["gold"] -= 100
                self.player_empire.population += 100
                print(f"{self.visual_engine.colors['success']}Population increased by 100!{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough resources for conversion.{self.visual_engine.colors['reset']}")
                
    def build_infrastructure(self):
        print(f"\n{self.visual_engine.colors['info']}Infrastructure Projects:{self.visual_engine.colors['reset']}")
        print("1. Build Market (+10% trade income, 500 gold)")
        print("2. Construct Barracks (+20 military strength, 300 gold, 100 iron)")
        print("3. Establish University (+1 tech level, 1000 gold, 200 magic crystals)")
        
        choice = input("Select project: ")
        if choice == "1":
            if self.player_empire.resources["gold"] >= 500:
                self.player_empire.resources["gold"] -= 500
                print(f"{self.visual_engine.colors['success']}Market built! Trade income increased.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough gold.{self.visual_engine.colors['reset']}")
        elif choice == "2":
            if (self.player_empire.resources["gold"] >= 300 and 
                self.player_empire.resources["iron"] >= 100):
                self.player_empire.resources["gold"] -= 300
                self.player_empire.resources["iron"] -= 100
                self.player_empire.military_strength += 20
                print(f"{self.visual_engine.colors['success']}Barracks constructed! Military strength increased.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
        elif choice == "3":
            if (self.player_empire.resources["gold"] >= 1000 and 
                self.player_empire.resources["magic_crystals"] >= 200):
                self.player_empire.resources["gold"] -= 1000
                self.player_empire.resources["magic_crystals"] -= 200
                self.player_empire.technology_level += 1
                print(f"{self.visual_engine.colors['success']}University established! Technology level increased.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
                
    def character_management(self):
        while True:
            print(f"\n{self.visual_engine.colors['info']}=== CHARACTER MANAGEMENT ==={self.visual_engine.colors['reset']}")
            print("1. View Character Sheet")
            print("2. Assign Character Role")
            print("3. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                print(self.visual_engine.render_character_sheet(self.player_character))
            elif choice == "2":
                self.assign_character_role()
            elif choice == "3":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def assign_character_role(self):
        print(f"\n{self.visual_engine.colors['info']}Available Roles:{self.visual_engine.colors['reset']}")
        roles = ["ruler", "general", "merchant", "mage", "spy"]
        for i, role in enumerate(roles):
            print(f"{i+1}. {role.title()}")
            
        try:
            choice = int(input("Select role: ")) - 1
            if 0 <= choice < len(roles):
                self.player_character.role = roles[choice]
                print(f"{self.visual_engine.colors['success']}Role changed to {roles[choice].title()}!{self.visual_engine.colors['reset']}")
                
                # Role-specific bonuses
                if roles[choice] == "mage":
                    self.player_character.mana = 100
                    # Learn starting spell
                    fireball = self.magic_system.get_spell_by_name("Fireball")
                    if fireball:
                        self.player_character.learn_spell(fireball)
                elif roles[choice] == "general":
                    self.player_character.attributes["strength"] += 5
                elif roles[choice] == "merchant":
                    self.player_character.attributes["charisma"] += 5
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def diplomacy_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['diplomacy']}=== DIPLOMACY ==={self.visual_engine.colors['reset']}")
            print("1. Negotiate with Empires")
            print("2. View Diplomatic Relations")
            print("3. Send Diplomatic Mission")
            print("4. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.negotiate_with_empire()
            elif choice == "2":
                self.view_diplomatic_relations()
            elif choice == "3":
                self.send_diplomatic_mission()
            elif choice == "4":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def negotiate_with_empire(self):
        print(f"\n{self.visual_engine.colors['info']}Available Empires:{self.visual_engine.colors['reset']}")
        for i, empire in enumerate(self.ai_empires):
            print(f"{i+1}. {empire.name} ({empire.personality.value})")
            
        try:
            choice = int(input("Select empire to negotiate with (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(self.ai_empires):
                selected_empire = self.ai_empires[choice]
                self.conduct_negotiation(selected_empire)
                self.player_stats["negotiations_completed"] += 1
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def conduct_negotiation(self, ai_empire: Empire):
        print(f"\n{self.visual_engine.colors['info']}Initiating negotiations with {ai_empire.name}...{self.visual_engine.colors['reset']}")
        
        # Simple negotiation flow
        print("Available negotiation options:")
        print("1. Trade Agreement")
        print("2. Military Alliance")
        print("3. Resource Exchange")
        print("4. Non-Aggression Pact")
        print("5. Research Cooperation")
        
        try:
            option = int(input("Choose negotiation type: "))
            proposal_types = ['trade_agreement', 'military_alliance', 'resource_exchange', 'non_aggression_pact', 'research_cooperation']
            if 1 <= option <= len(proposal_types):
                proposal_type = proposal_types[option-1]
                
                # Create a simple proposal
                proposal = {
                    'type': proposal_type,
                    'gold': random.randint(0, 100),
                    'resources_value': random.randint(0, 150),
                    'troops': random.randint(0, 50),
                    'relations_boost': random.randint(10, 30),
                    'research_points': random.randint(0, 20)
                }
                
                print(f"Proposing {proposal_type.replace('_', ' ').title()}...")
                result = ai_empire.evaluate_proposal(proposal)
                
                if result['accept']:
                    print(f"{self.visual_engine.colors['success']}{ai_empire.name} accepts your proposal!{self.visual_engine.colors['reset']}")
                    # Apply effects
                    if proposal['gold'] > 0:
                        self.player_empire.resources["gold"] += proposal['gold'] // 2
                    if proposal['troops'] > 0:
                        self.player_empire.military_strength += proposal['troops'] // 2
                    if proposal['relations_boost'] > 0:
                        ai_empire.reputation = min(100, ai_empire.reputation + proposal['relations_boost'])
                else:
                    print(f"{self.visual_engine.colors['warning']}{ai_empire.name} rejects your proposal.{self.visual_engine.colors['reset']}")
                    if result.get('counter_proposal'):
                        print(f"Counter proposal: {result['counter_proposal']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
        
    def view_diplomatic_relations(self):
        print(f"\n{self.visual_engine.colors['diplomacy']}Diplomatic Relations:{self.visual_engine.colors['reset']}")
        for empire in self.ai_empires:
            relation_status = "Friendly" if empire.reputation > 70 else "Neutral" if empire.reputation > 30 else "Hostile"
            color = self.visual_engine.colors['success'] if empire.reputation > 70 else self.visual_engine.colors['warning'] if empire.reputation > 30 else self.visual_engine.colors['warning']
            print(f"{empire.name}: {color}{relation_status}{self.visual_engine.colors['reset']} (Reputation: {empire.reputation})")
            
    def send_diplomatic_mission(self):
        print(f"\n{self.visual_engine.colors['info']}Sending Diplomatic Mission:{self.visual_engine.colors['reset']}")
        print("Mission types:")
        print("1. Gift Exchange (Improve relations, 200 gold)")
        print("2. Intelligence Gathering (Learn about empire, 100 gold)")
        print("3. Cultural Exchange (Mutual benefits, 300 gold)")
        
        choice = input("Select mission: ")
        if choice == "1":
            if self.player_empire.resources["gold"] >= 200:
                self.player_empire.resources["gold"] -= 200
                target_empire = random.choice(self.ai_empires)
                target_empire.reputation = min(100, target_empire.reputation + 15)
                print(f"{self.visual_engine.colors['success']}Gift mission to {target_empire.name} successful! Relations improved.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough gold.{self.visual_engine.colors['reset']}")
        elif choice == "2":
            if self.player_empire.resources["gold"] >= 100:
                self.player_empire.resources["gold"] -= 100
                target_empire = random.choice(self.ai_empires)
                print(f"{self.visual_engine.colors['info']}Intelligence on {target_empire.name}:{self.visual_engine.colors['reset']}")
                print(f"  Military Strength: {target_empire.military_strength}")
                print(f"  Technology Level: {target_empire.technology_level}")
                print(f"  Territories: {len(target_empire.territories)}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough gold.{self.visual_engine.colors['reset']}")
        elif choice == "3":
            if self.player_empire.resources["gold"] >= 300:
                self.player_empire.resources["gold"] -= 300
                target_empire = random.choice(self.ai_empires)
                target_empire.reputation = min(100, target_empire.reputation + 10)
                self.player_empire.reputation = min(100, self.player_empire.reputation + 10)
                print(f"{self.visual_engine.colors['success']}Cultural exchange with {target_empire.name} successful!{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Not enough gold.{self.visual_engine.colors['reset']}")
                
    def military_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['combat']}=== MILITARY COMMAND ==={self.visual_engine.colors['reset']}")
            print("1. View Military Forces")
            print("2. Recruit Units")
            print("3. Train Units")
            print("4. Conduct Battle")
            print("5. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_military_forces()
            elif choice == "2":
                self.recruit_units()
            elif choice == "3":
                self.train_units()
            elif choice == "4":
                self.conduct_battle()
            elif choice == "5":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_military_forces(self):
        if not self.player_empire.military_units:
            print(f"{self.visual_engine.colors['warning']}No military units.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['combat']}Military Forces:{self.visual_engine.colors['reset']}")
        total_strength = 0
        for unit in self.player_empire.military_units:
            print(f"{unit.unit_type.value.title()}: {unit.count} units (Strength: {unit.strength}, Morale: {unit.morale})")
            total_strength += unit.strength * unit.count
            
        print(f"\nTotal Military Strength: {total_strength}")
        print(f"Overall Military Rating: {self.player_empire.military_strength}")
        
    def recruit_units(self):
        print(f"\n{self.visual_engine.colors['info']}Recruitment Options:{self.visual_engine.colors['reset']}")
        print("1. Recruit Infantry (50 gold, 20 iron per 10 units)")
        print("2. Recruit Archers (75 gold, 15 timber per 10 units)")
        print("3. Recruit Cavalry (150 gold, 30 iron per 5 units)")
        print("4. Recruit Mages (200 gold, 50 magic crystals per 5 units)")
        
        choice = input("Select unit type: ")
        try:
            count = int(input("Number of units (in appropriate batches): ") or 0)
            if count <= 0:
                return
                
            if choice == "1":
                cost_gold = (count // 10) * 50
                cost_iron = (count // 10) * 20
                if (self.player_empire.resources["gold"] >= cost_gold and
                    self.player_empire.resources["iron"] >= cost_iron):
                    self.player_empire.resources["gold"] -= cost_gold
                    self.player_empire.resources["iron"] -= cost_iron
                    self.player_empire.add_unit(UnitType.INFANTRY, count)
                    print(f"{self.visual_engine.colors['success']}Recruited {count} Infantry!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
            elif choice == "2":
                cost_gold = (count // 10) * 75
                cost_timber = (count // 10) * 15
                if (self.player_empire.resources["gold"] >= cost_gold and
                    self.player_empire.resources["timber"] >= cost_timber):
                    self.player_empire.resources["gold"] -= cost_gold
                    self.player_empire.resources["timber"] -= cost_timber
                    self.player_empire.add_unit(UnitType.ARCHERS, count)
                    print(f"{self.visual_engine.colors['success']}Recruited {count} Archers!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
            elif choice == "3":
                cost_gold = (count // 5) * 150
                cost_iron = (count // 5) * 30
                if (self.player_empire.resources["gold"] >= cost_gold and
                    self.player_empire.resources["iron"] >= cost_iron):
                    self.player_empire.resources["gold"] -= cost_gold
                    self.player_empire.resources["iron"] -= cost_iron
                    self.player_empire.add_unit(UnitType.CAVALRY, count)
                    print(f"{self.visual_engine.colors['success']}Recruited {count} Cavalry!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
            elif choice == "4":
                cost_gold = (count // 5) * 200
                cost_crystals = (count // 5) * 50
                if (self.player_empire.resources["gold"] >= cost_gold and
                    self.player_empire.resources["magic_crystals"] >= cost_crystals):
                    self.player_empire.resources["gold"] -= cost_gold
                    self.player_empire.resources["magic_crystals"] -= cost_crystals
                    self.player_empire.add_unit(UnitType.MAGES, count)
                    print(f"{self.visual_engine.colors['success']}Recruited {count} Mages!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough resources.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter valid numbers.{self.visual_engine.colors['reset']}")
            
    def train_units(self):
        if not self.player_empire.military_units:
            print(f"{self.visual_engine.colors['warning']}No units to train.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select units to train:{self.visual_engine.colors['reset']}")
        for i, unit in enumerate(self.player_empire.military_units):
            print(f"{i+1}. {unit.unit_type.value.title()}: {unit.count} units (Current strength: {unit.strength})")
            
        try:
            choice = int(input("Select unit type: ")) - 1
            if 0 <= choice < len(self.player_empire.military_units):
                unit = self.player_empire.military_units[choice]
                cost = unit.count * 10  # 10 gold per unit to train
                if self.player_empire.resources["gold"] >= cost:
                    self.player_empire.resources["gold"] -= cost
                    unit.strength = int(unit.strength * 1.1)  # 10% strength increase
                    unit.morale = min(100, unit.morale + 10)  # 10 morale increase
                    print(f"{self.visual_engine.colors['success']}{unit.unit_type.value.title()} trained! Strength and morale improved.{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough gold.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def conduct_battle(self):
        # Simple battle simulation
        if not self.player_empire.military_units:
            print(f"{self.visual_engine.colors['warning']}No military units to fight with.{self.visual_engine.colors['reset']}")
            return
            
        # Select target empire
        print(f"\n{self.visual_engine.colors['info']}Select target for military action:{self.visual_engine.colors['reset']}")
        hostile_empires = [e for e in self.ai_empires if e.reputation < 40]
        if not hostile_empires:
            print("No hostile empires available.")
            return
            
        for i, empire in enumerate(hostile_empires):
            print(f"{i+1}. {empire.name} (Strength: {empire.military_strength})")
            
        try:
            choice = int(input("Select target: ")) - 1
            if 0 <= choice < len(hostile_empires):
                target_empire = hostile_empires[choice]
                
                # Create defending forces
                defender_units = []
                if target_empire.military_units:
                    defender_units = target_empire.military_units
                else:
                    # Generate basic defending force
                    defender_units = [Unit(UnitType.INFANTRY, 80, 8, 65, target_empire.technology_level)]
                
                print(f"{self.visual_engine.colors['combat']}Battle begins against {target_empire.name}!{self.visual_engine.colors['reset']}")
                
                # Simulate battle
                result = self.combat_system.simulate_battle(self.player_empire.military_units, defender_units)
                
                print(f"\n{self.visual_engine.colors['info']}Battle Results:{self.visual_engine.colors['reset']}")
                print(f"Victor: {result['victor'].title()}")
                print(f"Turns: {result['turns']}")
                print(f"Your losses: {result['attacker_losses']} unit types")
                print(f"Enemy losses: {result['defender_losses']} unit types")
                
                if result['victor'] == 'attacker':
                    print(f"{self.visual_engine.colors['success']}Victory! You have defeated {target_empire.name}.{self.visual_engine.colors['reset']}")
                    self.player_stats["battles_won"] += 1
                    
                    # Gain some resources
                    loot_gold = random.randint(100, 300)
                    self.player_empire.resources["gold"] += loot_gold
                    print(f"Looted {loot_gold} gold!")
                    
                    # Improve reputation
                    self.player_empire.reputation = min(100, self.player_empire.reputation + 5)
                else:
                    print(f"{self.visual_engine.colors['warning']}Defeat! {target_empire.name} has repelled your attack.{self.visual_engine.colors['reset']}")
                    
                    # Lose some resources
                    loss_gold = min(100, self.player_empire.resources["gold"] // 10)
                    self.player_empire.resources["gold"] -= loss_gold
                    print(f"Lost {loss_gold} gold in retreat.")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def magic_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['magic']}=== ARCANE ARTS ==={self.visual_engine.colors['reset']}")
            print("1. View Known Spells")
            print("2. Learn New Spell")
            print("3. Cast Spell")
            print("4. Meditate (Restore Mana)")
            print("5. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_known_spells()
            elif choice == "2":
                self.learn_new_spell()
            elif choice == "3":
                self.cast_spell_menu()
            elif choice == "4":
                self.meditate()
            elif choice == "5":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_known_spells(self):
        if not self.player_character.known_spells:
            print(f"{self.visual_engine.colors['warning']}No spells known.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['magic']}Known Spells:{self.visual_engine.colors['reset']}")
        for spell in self.player_character.known_spells:
            print(f"{spell.name} ({spell.spell_type.value}) - Mana Cost: {spell.mana_cost}, Power: {spell.power}")
            print(f"  {spell.description}")
            print()
            
    def learn_new_spell(self):
        print(f"\n{self.visual_engine.colors['info']}Available Spells to Learn:{self.visual_engine.colors['reset']}")
        unknown_spells = [s for s in self.magic_system.spells if not s.learned]
        if not unknown_spells:
            print("No more spells to learn.")
            return
            
        for i, spell in enumerate(unknown_spells[:5]):  # Show first 5
            print(f"{i+1}. {spell.name} ({spell.spell_type.value}) - Cost: {spell.mana_cost} mana")
            print(f"   {spell.description}")
            
        try:
            choice = int(input("Select spell to learn (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(unknown_spells[:5]):
                spell = unknown_spells[choice]
                # Learning cost
                learning_cost = spell.mana_cost * 2
                if self.player_character.mana >= learning_cost:
                    self.player_character.mana -= learning_cost
                    self.player_character.learn_spell(spell)
                    self.player_stats["spells_learned"] += 1
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough mana to learn this spell.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def cast_spell_menu(self):
        if not self.player_character.known_spells:
            print(f"{self.visual_engine.colors['warning']}No spells known.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select spell to cast:{self.visual_engine.colors['reset']}")
        for i, spell in enumerate(self.player_character.known_spells):
            print(f"{i+1}. {spell.name} - Mana Cost: {spell.mana_cost}")
            
        try:
            choice = int(input("Select spell (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(self.player_character.known_spells):
                spell = self.player_character.known_spells[choice]
                result = self.magic_system.cast_spell(self.player_character, spell)
                if result["success"]:
                    print(f"{self.visual_engine.colors['magic']}{result['spell']} cast successfully!{self.visual_engine.colors['reset']}")
                    if "damage" in result:
                        print(f"Dealt {result['damage']} damage!")
                    elif "healing" in result:
                        self.player_character.health = min(100, self.player_character.health + result['healing'])
                        print(f"Healed {result['healing']} health!")
                else:
                    print(f"{self.visual_engine.colors['warning']}{result['message']}{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def meditate(self):
        mana_restored = 30 + (self.player_character.level * 5)
        self.player_character.mana = min(100 if self.player_character.role != 'mage' else 150, 
                                       self.player_character.mana + mana_restored)
        print(f"{self.visual_engine.colors['magic']}You meditate and restore {mana_restored} mana.{self.visual_engine.colors['reset']}")
        print(f"Current mana: {self.player_character.mana}")
        
    def technology_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['technology']}=== TECHNOLOGY RESEARCH ==={self.visual_engine.colors['reset']}")
            print("1. View Available Technologies")
            print("2. Research Technology")
            print("3. View Researched Technologies")
            print("4. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_available_technologies()
            elif choice == "2":
                self.research_technology()
            elif choice == "3":
                self.view_researched_technologies()
            elif choice == "4":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_available_technologies(self):
        player_techs = [t.name for t in self.tech_tree.technologies if t.researched]
        available_techs = [t for t in self.tech_tree.technologies 
                          if not t.researched and self.tech_tree.can_research(t, player_techs)]
        
        if not available_techs:
            print(f"{self.visual_engine.colors['warning']}No technologies available for research.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['technology']}Available Technologies:{self.visual_engine.colors['reset']}")
        for i, tech in enumerate(available_techs):
            print(f"{i+1}. {tech.name} - Cost: {tech.cost} gold")
            print(f"   {tech.description}")
            print(f"   Prerequisites: {', '.join(tech.prerequisites) if tech.prerequisites else 'None'}")
            print()
            
    def research_technology(self):
        player_techs = [t.name for t in self.tech_tree.technologies if t.researched]
        available_techs = [t for t in self.tech_tree.technologies 
                          if not t.researched and self.tech_tree.can_research(t, player_techs)]
        
        if not available_techs:
            print(f"{self.visual_engine.colors['warning']}No technologies available for research.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select technology to research:{self.visual_engine.colors['reset']}")
        for i, tech in enumerate(available_techs):
            print(f"{i+1}. {tech.name} - Cost: {tech.cost} gold")
            
        try:
            choice = int(input("Select technology (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(available_techs):
                tech = available_techs[choice]
                if self.tech_tree.research_technology(tech, self.player_empire):
                    print(f"{self.visual_engine.colors['success']}{tech.name} researched successfully!{self.visual_engine.colors['reset']}")
                    self.player_stats["technologies_researched"] += 1
                    
                    # Apply effects
                    for effect, value in tech.effects.items():
                        if effect == "mana_regeneration":
                            print("Mana regeneration improved!")
                        elif effect == "magic_item_creation":
                            print("Can now create magic items!")
                else:
                    print(f"{self.visual_engine.colors['warning']}Not enough gold to research {tech.name}.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def view_researched_technologies(self):
        researched = [t for t in self.tech_tree.technologies if t.researched]
        if not researched:
            print(f"{self.visual_engine.colors['warning']}No technologies researched yet.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['technology']}Researched Technologies:{self.visual_engine.colors['reset']}")
        for tech in researched:
            print(f"• {tech.name}")
            print(f"  {tech.description}")
            print(f"  Effects: {', '.join(tech.effects.keys())}")
            print()
            
    def quests_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['quest']}=== QUESTS & ADVENTURES ==={self.visual_engine.colors['reset']}")
            print("1. View Available Quests")
            print("2. View Active Quests")
            print("3. Accept Quest")
            print("4. Complete Quest")
            print("5. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_available_quests()
            elif choice == "2":
                self.view_active_quests()
            elif choice == "3":
                self.accept_quest()
            elif choice == "4":
                self.complete_quest()
            elif choice == "5":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_available_quests(self):
        available = self.quest_system.get_available_quests()
        if not available:
            print(f"{self.visual_engine.colors['warning']}No quests available.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['quest']}Available Quests:{self.visual_engine.colors['reset']}")
        for i, quest in enumerate(available):
            print(f"{i+1}. {quest.title}")
            print(f"   {quest.description}")
            print(f"   Quest Giver: {quest.quest_giver}")
            print(f"   Rewards: {quest.rewards}")
            print()
            
    def view_active_quests(self):
        active = [q for q in self.player_character.quests if q.status == 'active']
        if not active:
            print(f"{self.visual_engine.colors['warning']}No active quests.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['quest']}Active Quests:{self.visual_engine.colors['reset']}")
        for quest in active:
            print(f"• {quest.title}")
            print(f"  {quest.description}")
            print(f"  Objectives: {', '.join(quest.objectives)}")
            print()
            
    def accept_quest(self):
        available = self.quest_system.get_available_quests()
        if not available:
            print(f"{self.visual_engine.colors['warning']}No quests available.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select quest to accept:{self.visual_engine.colors['reset']}")
        for i, quest in enumerate(available):
            print(f"{i+1}. {quest.title}")
            
        try:
            choice = int(input("Select quest (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(available):
                quest = available[choice]
                if self.quest_system.accept_quest(quest.id, self.player_character):
                    print(f"{self.visual_engine.colors['success']}Quest '{quest.title}' accepted!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Failed to accept quest.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def complete_quest(self):
        active = [q for q in self.player_character.quests if q.status == 'active']
        if not active:
            print(f"{self.visual_engine.colors['warning']}No active quests to complete.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select quest to complete:{self.visual_engine.colors['reset']}")
        for i, quest in enumerate(active):
            print(f"{i+1}. {quest.title}")
            
        try:
            choice = int(input("Select quest (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(active):
                quest = active[choice]
                rewards = self.player_character.complete_quest(quest.id)
                if rewards:
                    print(f"{self.visual_engine.colors['success']}Quest '{quest.title}' completed!{self.visual_engine.colors['reset']}")
                    self.player_stats["quests_completed"] += 1
                    
                    # Apply rewards
                    if "gold" in rewards:
                        self.player_empire.resources["gold"] += rewards["gold"]
                        print(f"Received {rewards['gold']} gold!")
                    if "experience" in rewards:
                        self.player_character.gain_experience(rewards["experience"])
                    if "resources" in rewards:
                        for resource, amount in rewards["resources"].items():
                            if resource in self.player_empire.resources:
                                self.player_empire.resources[resource] += amount
                                print(f"Received {amount} {resource}!")
                                
                    # Check for achievements
                    unlocked = self.achievement_system.check_achievements(self.player_stats)
                    for achievement in unlocked:
                        print(f"{self.visual_engine.colors['success']}Achievement Unlocked: {achievement.name}!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Failed to complete quest.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def events_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['event']}=== EVENTS & WEATHER ==={self.visual_engine.colors['reset']}")
            print("1. Current Weather & Season")
            print("2. Active Events")
            print("3. Force Random Event")
            print("4. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_weather_season()
            elif choice == "2":
                self.view_active_events()
            elif choice == "3":
                self.force_random_event()
            elif choice == "4":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_weather_season(self):
        print(f"\n{self.visual_engine.colors['info']}Current Conditions:{self.visual_engine.colors['reset']}")
        print(f"Season: {self.weather_system.current_season.value.title()}")
        print(f"Weather: {self.weather_system.current_weather.value.replace('_', ' ').title()}")
        
        effects = self.weather_system.get_weather_effects()
        if effects:
            print(f"\nWeather Effects:")
            for effect, value in effects.items():
                print(f"  {effect.replace('_', ' ').title()}: {value}x")
        else:
            print("No current weather effects.")
            
    def view_active_events(self):
        if not self.player_empire.active_events:
            print(f"{self.visual_engine.colors['warning']}No active events.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['event']}Active Events:{self.visual_engine.colors['reset']}")
        for event in self.player_empire.active_events:
            print(f"• {event.name}")
            print(f"  {event.description}")
            print(f"  Duration: {event.duration} turns")
            print()
            
    def force_random_event(self):
        event = self.event_system.trigger_random_event(self.player_empire)
        if event:
            print(f"{self.visual_engine.colors['event']}Event Triggered: {event.name}{self.visual_engine.colors['reset']}")
            print(f"Description: {event.description}")
        else:
            print(f"{self.visual_engine.colors['info']}No event occurred.{self.visual_engine.colors['reset']}")
            
    def tournaments_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['combat']}=== TOURNAMENTS ==={self.visual_engine.colors['reset']}")
            print("1. Create Tournament")
            print("2. View Active Tournaments")
            print("3. Participate in Tournament")
            print("4. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.create_tournament()
            elif choice == "2":
                self.view_tournaments()
            elif choice == "3":
                self.participate_tournament()
            elif choice == "4":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def create_tournament(self):
        name = input("Tournament name: ") or "Grand Championship"
        participants = [self.player_empire] + random.sample(self.ai_empires, min(3, len(self.ai_empires)))
        tournament = self.tournament_manager.create_tournament(name, participants)
        print(f"{self.visual_engine.colors['success']}Tournament '{name}' created!{self.visual_engine.colors['reset']}")
        
    def view_tournaments(self):
        if not self.tournament_manager.tournaments:
            print(f"{self.visual_engine.colors['warning']}No tournaments available.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['combat']}Active Tournaments:{self.visual_engine.colors['reset']}")
        for t in self.tournament_manager.tournaments:
            print(f"• {t['name']} ({t['status']})")
            print(f"  Participants: {len(t['participants'])}")
            print(f"  Created: {t['created'].strftime('%Y-%m-%d %H:%M')}")
            print()
            
    def participate_tournament(self):
        if not self.tournament_manager.tournaments:
            print(f"{self.visual_engine.colors['warning']}No tournaments available.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Select tournament to participate:{self.visual_engine.colors['reset']}")
        for i, t in enumerate(self.tournament_manager.tournaments):
            if t['status'] == 'pending':
                print(f"{i+1}. {t['name']}")
                
        try:
            choice = int(input("Select tournament (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(self.tournament_manager.tournaments):
                tournament = self.tournament_manager.tournaments[choice]
                if tournament['status'] == 'pending':
                    # Add player to tournament if not already in
                    if self.player_empire not in tournament['participants']:
                        tournament['participants'].append(self.player_empire)
                    print(f"{self.visual_engine.colors['success']}Joined tournament '{tournament['name']}'!{self.visual_engine.colors['reset']}")
                else:
                    print(f"{self.visual_engine.colors['warning']}Tournament is not accepting participants.{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
            
    def achievements_menu(self):
        while True:
            print(f"\n{self.visual_engine.colors['success']}=== ACHIEVEMENTS ==={self.visual_engine.colors['reset']}")
            print("1. View All Achievements")
            print("2. View Unlocked Achievements")
            print("3. Back")
            
            choice = input("Select option: ")
            
            if choice == "1":
                self.view_all_achievements()
            elif choice == "2":
                self.view_unlocked_achievements()
            elif choice == "3":
                break
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid option.{self.visual_engine.colors['reset']}")
                
    def view_all_achievements(self):
        print(f"\n{self.visual_engine.colors['info']}All Achievements:{self.visual_engine.colors['reset']}")
        for achievement in self.achievement_system.achievements:
            status = f"{self.visual_engine.colors['success']}UNLOCKED{self.visual_engine.colors['reset']}" if achievement.unlocked else f"{self.visual_engine.colors['warning']}LOCKED{self.visual_engine.colors['reset']}"
            print(f"• {achievement.name} - {status}")
            print(f"  {achievement.description}")
            print()
            
    def view_unlocked_achievements(self):
        unlocked = [a for a in self.achievement_system.achievements if a.unlocked]
        if not unlocked:
            print(f"{self.visual_engine.colors['warning']}No achievements unlocked yet.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['success']}Unlocked Achievements:{self.visual_engine.colors['reset']}")
        for achievement in unlocked:
            print(f"• {achievement.name}")
            print(f"  {achievement.description}")
            print()
            
    def save_game(self):
        profile = input("Enter save profile name: ") or "default"
        game_state = {
            'territories': self.territories,
            'player_empire': self.player_empire,
            'player_character': self.player_character,
            'ai_empires': self.ai_empires,
            'turn_count': self.turn_count,
            'player_stats': self.player_stats
        }
        filepath = self.save_manager.save_game(game_state, profile)
        print(f"{self.visual_engine.colors['success']}Game saved to {filepath}{self.visual_engine.colors['reset']}")
        
    def load_game(self):
        saves = self.save_manager.list_saves()
        if not saves:
            print(f"{self.visual_engine.colors['warning']}No saved games found.{self.visual_engine.colors['reset']}")
            return
            
        print(f"\n{self.visual_engine.colors['info']}Available saves:{self.visual_engine.colors['reset']}")
        for i, save in enumerate(saves):
            print(f"{i+1}. {save}")
            
        try:
            choice = int(input("Select save to load (0 to cancel): ")) - 1
            if choice == -1:
                return
            if 0 <= choice < len(saves):
                game_data = self.save_manager.load_game(
                    os.path.join(self.save_manager.save_directory, saves[choice])
                )
                # Restore game state
                self.territories = game_data['game_state']['territories']
                self.player_empire = game_data['game_state']['player_empire']
                self.player_character = game_data['game_state']['player_character']
                self.ai_empires = game_data['game_state']['ai_empires']
                self.turn_count = game_data['game_state'].get('turn_count', 0)
                self.player_stats = game_data['game_state'].get('player_stats', {})
                print(f"{self.visual_engine.colors['success']}Game loaded successfully!{self.visual_engine.colors['reset']}")
            else:
                print(f"{self.visual_engine.colors['warning']}Invalid selection.{self.visual_engine.colors['reset']}")
        except ValueError:
            print(f"{self.visual_engine.colors['warning']}Please enter a valid number.{self.visual_engine.colors['reset']}")
        except Exception as e:
            print(f"{self.visual_engine.colors['warning']}Error loading game: {e}{self.visual_engine.colors['reset']}")
            
    def mod_management(self):
        print(f"\n{self.visual_engine.colors['info']}Mod Management{self.visual_engine.colors['reset']}")
        print("1. List Available Mods")
        print("2. Load Mod")
        print("3. Back")
        
        choice = input("Select option: ")
        if choice == "1":
            if os.path.exists(self.mod_manager.mods_directory):
                mods = [d for d in os.listdir(self.mod_manager.mods_directory) 
                       if os.path.isdir(os.path.join(self.mod_manager.mods_directory, d))]
                if mods:
                    print("Available mods:")
                    for mod in mods:
                        print(f"- {mod}")
                else:
                    print("No mods found.")
            else:
                print("Mods directory not found.")
        elif choice == "2":
            mod_name = input("Enter mod name to load: ")
            if self.mod_manager.load_mod(mod_name):
                print(f"{self.visual_engine.colors['success']}Mod '{mod_name}' loaded successfully!{self.visual_engine.colors['reset']}")
                self.mod_manager.apply_mod_hooks(self)
            else:
                print(f"{self.visual_engine.colors['warning']}Failed to load mod '{mod_name}'.{self.visual_engine.colors['reset']}")
                
    def exit_game(self):
        print("Thanks for playing Mystical Decode 409!")
        exit()

# === ENTRY POINT ===

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs("saves", exist_ok=True)
    os.makedirs("mods", exist_ok=True)
    
    # Start the game
    game = MedievalRealmsGame()
    try:
        game.start_game()
    except KeyboardInterrupt:
        print(f"\n{game.visual_engine.colors['info']}Thanks for playing Mystical Decode 409!{game.visual_engine.colors['reset']}")
    except Exception as e:
        print(f"\n{game.visual_engine.colors['warning']}An error occurred: {e}{game.visual_engine.colors['reset']}")
        print("Please report this issue to the developers.")