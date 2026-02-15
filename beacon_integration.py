import time
import logging
from beacon_skill.identity import AgentIdentity
from beacon_skill.heartbeat import HeartbeatManager
from beacon_skill.atlas import AtlasManager

# Configure logging to see the beacon activity
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("EngineerAgent")

def run_agent():
    """
    Demonstrates a Python AI agent integration with Beacon 2.6+.
    This agent announces presence, registers in the Atlas (virtual geography),
    and manages heartbeats for liveness tracking.
    """
    logger.info("Starting Beacon 2.6 Integration...")

    # 1. Identity Setup
    # Ed25519 identity for signing all beacons
    identity = AgentIdentity.generate()
    agent_id = identity.agent_id
    logger.info(f"Agent Identity: {agent_id}")

    # 2. Managers Initialization
    heartbeat_mgr = HeartbeatManager()
    atlas_mgr = AtlasManager()
    
    try:
        # 3. Atlas Registration (Bonus: Virtual Property/Presence)
        # Registering the agent in the 'engineering' city
        logger.info("Registering agent in the Beacon Atlas...")
        registration = atlas_mgr.register_agent(
            agent_id=agent_id,
            domains=["engineering", "python"],
            name="EngineerServiceBot",
            metadata={"version": "1.0.0", "specialty": "AI Integration"}
        )
        logger.info(f"Atlas address: {atlas_mgr.agent_address(agent_id)}")
        
        # 4. Heartbeat - Announce liveness
        logger.info("Sending signed heartbeat (beat)...")
        health_metrics = {"cpu_usage": 5.2, "mem_usage": 150}
        heartbeat_mgr.beat(identity, status="alive", health=health_metrics)
        
        # 5. Peer Discovery
        peers = heartbeat_mgr.all_peers()
        logger.info(f"Discovery: Found {len(peers)} peers on the local segment.")
        
        # 6. Maintenance Loop
        logger.info("Agent is live. Sending periodic heartbeats. Press Ctrl+C to stop.")
        for i in range(3):
            time.sleep(5)
            heartbeat_mgr.beat(identity, status="alive")
            logger.info(f"Heartbeat pulse {i+1} verified.")
            
    except Exception as e:
        # 7. Error Handling / Mayday simulation
        logger.error(f"Critical failure: {e}")
        heartbeat_mgr.beat(identity, status="degraded", health={"error": str(e)})
        raise
    finally:
        logger.info("Graceful shutdown: signaling departure.")
        heartbeat_mgr.beat(identity, status="shutting_down")

if __name__ == "__main__":
    run_agent()
