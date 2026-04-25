import { useContext, useEffect, useMemo, useState } from 'react'
import InfoEditor from './components/InfoEditor/InfoEditor.jsx'
import InfoEditorAdd from './components/InfoEditorAdd/InfoEditorAdd.jsx'

import {
	closestCenter,
	DndContext,
	MouseSensor,
	TouchSensor,
	useSensor,
	useSensors,
} from '@dnd-kit/core'
import { restrictToVerticalAxis } from '@dnd-kit/modifiers'
import {
	arrayMove,
	SortableContext,
	useSortable,
	verticalListSortingStrategy,
} from '@dnd-kit/sortable'
import { CSS } from '@dnd-kit/utilities'

import { labelDataContext } from '@Editor/Editor.jsx'
import styles from './InfoEditorContainer.module.scss'

export default function InfoEditorContainer() {
	const { labelData, setLabelData } = useContext(labelDataContext)

	// 1) ЛЕНИВАЯ инициализация из контекста (вместо useEffect)
	const [items, setItems] = useState(() => {
		const src = Array.isArray(labelData?.extra_info) ? labelData.extra_info : []
		return src.map((v, idx) => ({ id: `init-${idx}`, value: String(v) }))
	})

	// 2) Синхронизируем ТОЛЬКО здесь (после изменения items)
	useEffect(() => {
		setLabelData(prev => ({ ...prev, extra_info: items }))
	}, [items, setLabelData])

	const sensors = useSensors(
		useSensor(MouseSensor, { activationConstraint: { distance: 6 } }),
		useSensor(TouchSensor, { activationConstraint: { delay: 0, tolerance: 5 } })
	)

	const handleDragEnd = ({ active, over }) => {
		if (!over || active.id === over.id) return
		setItems(prev => {
			const oldIndex = prev.findIndex(i => i.id === active.id)
			const newIndex = prev.findIndex(i => i.id === over.id)
			return arrayMove(prev, oldIndex, newIndex)
		})
	}

	const handleChange = (id, next) => {
		setItems(prev => prev.map(i => (i.id === id ? { ...i, value: next } : i)))
	}

	const handleDelete = id => {
		setItems(prev => prev.filter(i => i.id !== id))
	}

	const sortableIds = useMemo(() => items.map(i => i.id), [items])

	return (
		<>
			<DndContext
				sensors={sensors}
				collisionDetection={closestCenter}
				onDragEnd={handleDragEnd}
				modifiers={[restrictToVerticalAxis]}
			>
				<SortableContext
					items={sortableIds}
					strategy={verticalListSortingStrategy}
				>
					<div className={styles.InfoEditorContainer}>
						<ul style={{ listStyle: 'none', margin: 0, padding: 0 }}>
							{items.map(item => (
								<SortableInfoEditor
									key={item.id}
									id={item.id}
									value={item.value}
									onChange={v => handleChange(item.id, v)}
									onDelete={() => handleDelete(item.id)}
								/>
							))}
						</ul>
					</div>
				</SortableContext>
			</DndContext>

			<InfoEditorAdd
				onAdd={() => {
					const id = String(Date.now())
					setItems(prev => [...prev, { id, value: '' }])
				}}
			/>
		</>
	)
}

function SortableInfoEditor({ id, value, onChange, onDelete }) {
	const {
		attributes,
		listeners,
		setNodeRef,
		transform,
		transition,
		isDragging,
	} = useSortable({ id })

	const style = {
		transform: CSS.Transform.toString(transform),
		transition,
		opacity: isDragging ? 0.7 : 1,
	}

	return (
		<li ref={setNodeRef} style={style}>
			<InfoEditor
				id={id}
				value={value}
				onChange={onChange}
				onDelete={onDelete}
				handleProps={{ ...attributes, ...listeners }}
			/>
		</li>
	)
}
