from agents.sample_agent.agent import load_config

def test_config_loads():
    cfg = load_config()
    assert "model" in cfg
    assert "system_prompt" in cfg
