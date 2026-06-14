# 01. AI Agents

An **agent** (tác nhân) receives information from an environment, processes it, and chooses an action.

```text
Perception / Input -> Agent Program -> Action / Output
```

## Examples

| Agent | Environment | Actions |
| --- | --- | --- |
| Vacuum robot | Room | Move, clean |
| Game AI | Board | Make a move |
| Map app | Road map | Choose a route |
| Chatbot | User question | Answer |
| Self-driving car | Road | Turn, brake, accelerate |

## PEAS

PEAS describes an agent task.

| Part | Meaning | Vacuum robot example |
| --- | --- | --- |
| Performance | score criteria (tiêu chí đánh giá) | clean, fast, low battery use |
| Environment | world around agent (môi trường) | room |
| Actuators | action parts (bộ phận hành động) | wheels, vacuum motor |
| Sensors | input parts (cảm biến) | camera, dust sensor |

## Agent Types

| Type | Simple meaning |
| --- | --- |
| Simple reflex agent | reacts to current percept only |
| Model-based agent | remembers an internal model (mô hình bên trong) |
| Goal-based agent | chooses actions to reach a goal |
| Utility-based agent | chooses actions with best score |
| Learning agent | improves from experience |
