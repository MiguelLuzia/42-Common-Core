/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   sort_medium.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mitavare <mitavare@student.42lisboa.com    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/23 18:15:10 by dboryey           #+#    #+#             */
/*   Updated: 2026/11/30 12:05:30 by mitavare         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static int	calc_sqrt(int n)
{
	int	i;

	if (n <= 1)
		return (1);
	i = 1;
	while (i + 1 <= n / (i + 1))
		i++;
	return (i);
}

static void	push_one(t_data *data, int limit, int chunk)
{
	pb(data);
	if (data->b->index < limit - chunk / 2)
		rb(data);
}

static void	push_chunks(t_data *data, int chunk)
{
	int	limit;
	int	pushed;
	int	total;

	total = stack_size(data->a);
	limit = chunk;
	pushed = 0;
	while (pushed < total)
	{
		if (data->a->index < limit)
		{
			push_one(data, limit, chunk);
			pushed++;
		}
		else
			ra(data);
		if (pushed >= limit)
			limit += chunk;
	}
}

void	sort_medium(t_data *data)
{
	int	chunk;

	chunk = calc_sqrt(stack_size(data->a)) * 5 / 2;
	push_chunks(data, chunk);
	while (data->b)
	{
		rotate_b_top(data, find_max(data->b));
		pa(data);
	}
}
