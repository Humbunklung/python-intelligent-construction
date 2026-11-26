import math

class Node2D():

    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y

class Column():
    def __init__(self, node1, node2, radius, density):
        self.node1 = node1
        self.node2 = node2
        self.radius = radius
        self.density = density

    def length(self):
        return math.sqrt((self.node2.x - self.node1.x) ** 2 + (self.node2.y - self.node1.y) ** 2)

    def volume(self):
        return math.pi * (self.radius ** 2) * self.length()

    def weight(self):
        return self.volume() * self.density

class Beam():
    def __init__(self, node1, node2, width, height, density):
        self.node1 = node1
        self.node2 = node2
        self.width = width
        self.height = height
        self.density = density

    def length(self):
        return math.sqrt((self.node2.x - self.node1.x) ** 2 + (self.node2.y - self.node1.y) ** 2)

    def volume(self):
        return self.width * self.height * self.length()

    def weight(self):
        return self.volume() * self.density    

class FrameStruct():
    def __init__(self, total_height, total_width, floor_count, span_count, column_size, beam_height, beam_width, density):
        self.total_height = total_height
        self.total_width = total_width
        self.floor_count = floor_count
        self.span_count = span_count
        self.column_size = column_size
        self.beam_height = beam_height
        self.beam_width = beam_width
        self.density = density

        self.nodes = self.create_nodes()
        self.beams = self.create_beams(self.nodes)
        self.columns = self.create_columns(self.nodes)

    def span(self):
        return self.total_width / self.span_count

    def floor_height(self):
        return self.total_height / self.floor_count

    # 创建节点地图，并根据节点地图创建各个节点（柱和梁）
    def create_nodes(self):
        nodes = {}
        node_id = 1
        for floor in range(self.floor_count + 1):
            for span in range(self.span_count + 1):
                x = span * self.span()
                y = floor * self.floor_height()
                nodes[node_id] = Node2D(node_id, x, y)
                node_id += 1
        return nodes

    # 创建梁对象
    def create_beams(self, nodes):
        beams = []
        for floor in range(1, self.floor_count + 1):
            for span in range(self.span_count):
                node1_id = (floor - 1) * (self.span_count + 1) + span + 1
                node2_id = node1_id + 1
                beams.append(Beam(nodes[node1_id], nodes[node2_id], self.beam_width, self.beam_height, self.density))
        return beams

    # 创建柱对象
    def create_columns(self, nodes):
        columns = []
        for floor in range(self.floor_count):
            for span in range(self.span_count + 1):
                node1_id = floor * (self.span_count + 1) + span + 1
                node2_id = node1_id + (self.span_count + 1)
                columns.append(Column(nodes[node1_id], nodes[node2_id], self.column_size, self.density))
        return columns
        
    # 计算总重量
    def total_weight(self):
        total_weight = 0
        for beam in self.beams:
            total_weight += beam.weight()
        for column in self.columns:
            total_weight += column.weight()
        return total_weight

    # 计算总体积
    def total_volume(self):
        total_volume = 0
        for beam in self.beams:
            total_volume += beam.volume()
        for column in self.columns:
            total_volume += column.volume()
        return total_volume

    # 打印节点列表
    def print_nodes(self):
        print('*********************************************************')
        for node_id, node in self.nodes.items():
            print(f"Node {node_id}: ({node.x}, {node.y})")        
        print('*********************************************************')    

    # 打印梁列表
    def print_beams(self):
        print('*********************************************************')
        for i, beam in enumerate(self.beams):
            print(f"Beam {i + 1}: Node {beam.node1.id} to Node {beam.node2.id}, Length: {beam.length():.2f}, Volume: {beam.volume():.2f}, Weight: {beam.weight():.2f}")
        print('*********************************************************')    

    # 打印柱列表
    def print_columns(self):
        print('*********************************************************')
        for i, column in enumerate(self.columns):
            print(f"Column {i + 1}: Node {column.node1.id} to Node {column.node2.id}, Length: {column.length():.2f}, Volume: {column.volume():.2f}, Weight: {column.weight():.2f}")
        print('*********************************************************')    

if __name__ == "__main__":
    frame = FrameStruct(total_height=24, total_width=21, floor_count=6, span_count=4, column_size=0.4, beam_height=0.8, beam_width=0.4, density=2500)
    frame.print_nodes()
    frame.print_beams()
    frame.print_columns()        