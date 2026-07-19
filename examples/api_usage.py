from cse.graph_v1.graph_builder import GraphBuilder
from cse.missing_d.detector import MissingDDetector
from cse.chg_repair.repair_engine import RepairEngine
from cse.stability.coherence_checker import CoherenceChecker

text = "The glass broke because it fell."

graph = GraphBuilder().build(text)
gaps = MissingDDetector().detect(graph)
repaired = RepairEngine().repair(graph, gaps)
stable = CoherenceChecker().check(repaired)

print("Graph:", graph)
print("Gaps:", gaps)
print("Stable:", stable)
