import os
import sys
import unittest

import tensorflow as tf

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from convert_relu6 import convertRelu6


class TestConvertRelu6(unittest.TestCase):
    def test_consecutive_relu6_nodes_are_all_converted(self):
        graph = tf.Graph()
        with graph.as_default():
            x = tf.placeholder(tf.float32, [10, 10], name='input')
            y1 = tf.nn.relu6(x, name='relu6_1')
            tf.nn.relu6(y1, name='relu6_2')

        graph_def = convertRelu6(graph.as_graph_def())

        relu6_nodes = [n for n in graph_def.node if n.op == 'Relu6']
        self.assertEqual(len(relu6_nodes), 0)


if __name__ == '__main__':
