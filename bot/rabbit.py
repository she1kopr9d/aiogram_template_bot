import config
import utils.rabbitmq_rpc

broker = utils.rabbitmq_rpc.RPCBroker(config.settings.rabbitmq_url)
